"""
FastAPI server exposing the Retail AI Agent backend to the React
frontend. This is a thin HTTP layer over the existing, unchanged
agents/tools/services — no agent logic lives here.

Run from the project root:
    uvicorn server.main:app --reload --port 8000
"""

import os
import sys
import uuid
from pathlib import Path
from typing import Optional, Any

# Make sure the project root (where agents/, tools/, services/,
# database/ live) is importable regardless of the working directory
# uvicorn was launched from.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import config  # noqa: E402  (loads .env)

from fastapi import FastAPI, HTTPException  # noqa: E402
from fastapi.middleware.cors import CORSMiddleware  # noqa: E402
from pydantic import BaseModel  # noqa: E402

from langchain_core.messages import AIMessage, ToolMessage  # noqa: E402

from services.retail_agent import RetailService  # noqa: E402
from database.insights import (  # noqa: E402
    get_top_suppliers,
    get_sales_overview,
    get_inventory_snapshot,
)


app = FastAPI(title="Retail AI Agent API")

# Comma-separated list of allowed frontend origins, e.g.
# "https://your-app.vercel.app,http://localhost:5173"
# Defaults to "*" (everything) for local development convenience.
_origins_env = os.getenv("ALLOWED_ORIGINS", "*")
ALLOWED_ORIGINS = (
    ["*"] if _origins_env.strip() == "*"
    else [o.strip() for o in _origins_env.split(",") if o.strip()]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


TOOL_LABELS = {
    "inventory_tool": "Inventory",
    "sales_tool": "Sales",
    "report_tool": "Report",
    "action_tool": "Action",
}


# ==========================================================
# Schemas
# ==========================================================

class ChatRequest(BaseModel):
    message: str
    thread_id: Optional[str] = None
    client_name: str = "Northwind"
    company_name: str = "Northwind Traders"
    user_role: str = "Manager"


class ResumeRequest(BaseModel):
    thread_id: str
    decision: str  # "approve" | "reject"
    edited_arguments: Optional[dict[str, Any]] = None
    client_name: str = "Northwind"
    company_name: str = "Northwind Traders"
    user_role: str = "Manager"


class TraceStep(BaseModel):
    type: str  # "route" | "result"
    agent: str
    detail: str


class PendingAction(BaseModel):
    tool: str
    arguments: dict[str, Any]
    description: str


class ChatResponse(BaseModel):
    thread_id: str
    reply: str
    trace: list[TraceStep]
    interrupted: bool = False
    pending_action: Optional[PendingAction] = None


# ==========================================================
# Shared helpers
# ==========================================================

def _build_trace(messages: list) -> list[TraceStep]:
    """
    Walk the Supervisor's message trajectory and turn it into trace
    steps the frontend can render as a timeline / activity feed.
    """

    trace: list[TraceStep] = []

    for message in messages:

        if isinstance(message, AIMessage) and message.tool_calls:

            for call in message.tool_calls:

                agent = TOOL_LABELS.get(call["name"], call["name"])

                trace.append(
                    TraceStep(
                        type="route",
                        agent=agent,
                        detail=f"Routing to {agent} Agent",
                    )
                )

        elif isinstance(message, ToolMessage):

            agent = TOOL_LABELS.get(message.name, message.name)

            trace.append(
                TraceStep(
                    type="result",
                    agent=agent,
                    detail="Returned a result",
                )
            )

    return trace


def _build_response(thread_id: str, response: dict) -> ChatResponse:
    """
    Turn a raw LangGraph response (from either a fresh invoke or a
    resume) into the API's ChatResponse shape, handling the
    interrupted-and-waiting-for-approval case consistently.
    """

    if "__interrupt__" in response:

        interrupt_obj = response["__interrupt__"][0]
        payload = interrupt_obj.value or {}

        return ChatResponse(
            thread_id=thread_id,
            reply=payload.get(
                "description",
                "Approval required before I can continue.",
            ),
            trace=[],
            interrupted=True,
            pending_action=PendingAction(
                tool=payload.get("tool", "unknown"),
                arguments=payload.get("arguments", {}),
                description=payload.get("description", ""),
            ),
        )

    trace = _build_trace(response.get("messages", []))
    reply = response["messages"][-1].content

    return ChatResponse(
        thread_id=thread_id,
        reply=reply,
        trace=trace,
        interrupted=False,
    )


# ==========================================================
# Routes
# ==========================================================

@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    thread_id = req.thread_id or str(uuid.uuid4())

    try:
        response = RetailService.invoke(
            req.message,
            thread_id=thread_id,
            client_name=req.client_name,
            company_name=req.company_name,
            user_role=req.user_role,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return _build_response(thread_id, response)


@app.post("/api/chat/resume", response_model=ChatResponse)
def resume_chat(req: ResumeRequest):
    """
    Continue a conversation that's paused waiting for approval on a
    database modification (see tools/action_tool.py).
    """

    try:
        response = RetailService.resume(
            decision=req.decision,
            thread_id=req.thread_id,
            edited_arguments=req.edited_arguments,
            client_name=req.client_name,
            company_name=req.company_name,
            user_role=req.user_role,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return _build_response(req.thread_id, response)


@app.get("/api/insights")
def insights():

    try:
        return {
            "top_suppliers": get_top_suppliers(limit=5),
            "sales_overview": get_sales_overview(),
            "inventory_snapshot": get_inventory_snapshot(),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
