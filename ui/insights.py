import streamlit as st

from database.insights import (
    get_top_suppliers,
    get_sales_overview,
    get_inventory_snapshot,
)


def _sparkline_svg(values: list[float], color: str, width=220, height=44) -> str:
    """
    Tiny inline SVG line chart — no chart library needed for
    a sparkline this simple.
    """

    if not values or len(values) < 2:
        return ""

    lo, hi = min(values), max(values)
    span = (hi - lo) or 1

    step = width / (len(values) - 1)

    points = []

    for i, v in enumerate(values):
        x = i * step
        y = height - ((v - lo) / span) * (height - 6) - 3
        points.append(f"{x:.1f},{y:.1f}")

    path = " ".join(points)

    area_path = f"0,{height} " + path + f" {width},{height}"

    return f"""
<svg class="rai-sparkline" viewBox="0 0 {width} {height}"
     width="100%" height="{height}" preserveAspectRatio="none">
    <polyline points="{area_path}" fill="{color}22" stroke="none" />
    <polyline points="{path}" fill="none" stroke="{color}"
              stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
</svg>
"""


class InsightsUI:
    """
    Live Insights panel. Every number here comes from a direct,
    read-only query against the real Northwind database — nothing
    is hardcoded. It re-queries on every Streamlit rerun, so it
    reflects the current data.
    """

    @staticmethod
    def _header(title: str):

        st.markdown(
            f"""
<div class="rai-insight-header">
    <span class="rai-insight-title">{title}</span>
    <span class="rai-insight-refresh">
        <span class="dot"></span> Live
    </span>
</div>
""",
            unsafe_allow_html=True,
        )

    @staticmethod
    def render_top_suppliers():

        with st.container(border=True):

            InsightsUI._header("Top 5 Suppliers")

            suppliers = get_top_suppliers(limit=5)

            if not suppliers:
                st.caption("No sales data available.")
                return

            rows = ""

            for i, s in enumerate(suppliers, start=1):
                rows += f"""
<tr>
    <td class="rank">{i}.</td>
    <td class="name">{s['supplier']}</td>
    <td class="value">${s['total_sales']:,.0f}</td>
</tr>
"""

            st.markdown(
                f'<table class="rai-insight-table">{rows}</table>',
                unsafe_allow_html=True,
            )

    @staticmethod
    def render_sales_overview():

        with st.container(border=True):

            InsightsUI._header("Sales Overview")

            data = get_sales_overview()

            trend_values = [t["total"] for t in data["trend"][-12:]]

            st.markdown(
                _sparkline_svg(trend_values, "#818cf8"),
                unsafe_allow_html=True,
            )

            change = data["change_pct"]

            change_html = ""

            if change is not None:
                direction = "up" if change >= 0 else "down"
                arrow = "▲" if change >= 0 else "▼"
                change_html = (
                    f'<span class="rai-insight-change {direction}">'
                    f'{arrow} {abs(change)}%</span>'
                )

            st.markdown(
                f"""
<p class="rai-insight-big">${data['total_sales']:,.0f}{change_html}</p>
<p class="rai-insight-caption">Total sales, all-time · vs previous month</p>
""",
                unsafe_allow_html=True,
            )

    @staticmethod
    def render_inventory_snapshot():

        with st.container(border=True):

            InsightsUI._header("Inventory Snapshot")

            data = get_inventory_snapshot()

            st.markdown(
                f"""
<div class="rai-insight-grid">
    <div>
        <div class="rai-insight-stat-value" style="color:#818cf8;">
            {data['active_products']}
        </div>
        <div class="rai-insight-stat-label">Active</div>
    </div>
    <div>
        <div class="rai-insight-stat-value" style="color:#fb7185;">
            {data['low_stock']}
        </div>
        <div class="rai-insight-stat-label">Low Stock</div>
    </div>
    <div>
        <div class="rai-insight-stat-value" style="color:#fbbf24;">
            {data['categories']}
        </div>
        <div class="rai-insight-stat-label">Categories</div>
    </div>
</div>
""",
                unsafe_allow_html=True,
            )

    @staticmethod
    def render():

        st.markdown(
            '<p class="rai-insight-title" style="font-size:15px;">'
            "Live Insights</p>",
            unsafe_allow_html=True,
        )

        InsightsUI.render_top_suppliers()
        InsightsUI.render_sales_overview()
        InsightsUI.render_inventory_snapshot()
