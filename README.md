# Retail AI Agent

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-multi--agent-1C3C3C)](https://www.langchain.com/langgraph)
[![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-frontend-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A multi-agent AI assistant for retail businesses. A Supervisor agent routes natural-language questions to specialized agents for inventory, sales, reporting, and human-approved database actions — built on LangChain/LangGraph, with a FastAPI backend and a React frontend.

<!--
  Add a screenshot or short GIF of the app running here. Example once you have one:
  ![Retail AI Agent demo](docs/demo.gif)
-->

## Features

- **Multi-agent architecture** — a Supervisor agent routes every request to the right specialist:
  - **Inventory Agent** — stock levels, low-stock/out-of-stock alerts, product & supplier info
  - **Sales Agent** — revenue, top customers, top products, sales trends
  - **Report Agent** — executive summaries and business reports
  - **Action Agent** — updates prices, stock, or products, gated behind a human-in-the-loop approval step
- **Human-in-the-loop approvals** — any database write pauses for explicit approval, with an editable review card before it runs
- **Live Insights** — a dashboard panel backed by real, direct SQL queries (top suppliers, sales overview with trend, inventory snapshot) — not mocked data
- **Markdown-formatted chat responses** with a streaming-style typewriter effect
- **Dark and light themes**, persisted across sessions
- Built on the Northwind sample retail database (SQLite)

## Tech stack

Backend: Python, LangChain, LangGraph, FastAPI, SQLite
Frontend: React, Vite, Tailwind CSS

## Project structure

Retail-AI-Agent/
├── agents/          # Supervisor + specialist agent definitions
├── tools/           # Tool wrappers each agent uses (SQL, schema, write actions)
├── prompts/         # System prompts for each agent
├── context/         # Shared request context (client, company, role)
├── state/           # Shared LangGraph state schema
├── services/        # Framework-agnostic service layer (RetailService)
├── database/        # SQLite connection, write helpers, insights queries
├── server/          # FastAPI app exposing /api/chat, /api/chat/resume, /api/insights
└── frontend/        # React + Vite + Tailwind UI

## Setup

### Prerequisites

- Python 3.10+
- Node.js 18+
- An OpenAI API key (https://platform.openai.com/api-keys) — required, the agents won't respond without one

### Backend

cd Retail-AI-Agent
pip install -r requirements.txt
cp .env.example .env
# then add your OPENAI_API_KEY to .env
python -m uvicorn server.main:app --reload --port 8000

### Frontend

cd Retail-AI-Agent/frontend
npm install
npm run dev

Then open the URL Vite prints (usually http://localhost:5173).

## Architecture notes

- The Supervisor is the only agent the user talks to directly; it routes every request to exactly one specialist tool and returns that tool's response unchanged.
- The Action Agent proposes a database change (tool + arguments) without executing it. The Supervisor's own graph pauses via LangGraph's interrupt() until a human approves, edits, or rejects the change — only then does it run.
- Live Insights bypasses the LLM entirely for dashboard widgets — direct SQL queries keep the dashboard fast and cheap to refresh, and don't require an API key to view.

## API endpoints

Method   Path                 Description
GET      /api/health          Health check
POST     /api/chat            Send a message, get a routed response
POST     /api/chat/resume     Approve/reject/edit a pending database action
GET      /api/insights        Live dashboard data (suppliers, sales, inventory) — no API key required

## Deployment

- Backend: deployable to Render, Railway, or any host that runs `uvicorn server.main:app --host 0.0.0.0 --port $PORT`. Set OPENAI_API_KEY and ALLOWED_ORIGINS as environment variables.
- Frontend: deployable to Vercel or Netlify. Set VITE_API_BASE to your deployed backend's URL (e.g. https://your-backend.onrender.com/api).

## Known limitations

- insert_product requires numeric supplier_id/category_id — the Action Agent can't resolve a supplier or category name to its ID on its own yet.
- The free tiers of most hosting platforms spin down after inactivity, causing a slow first request.
- Requires your own OpenAI API key — there's no bundled or shared key, by design.

## License

MIT