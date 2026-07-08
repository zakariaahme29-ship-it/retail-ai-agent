import Sparkline from "./Sparkline"

function PanelHeader({ title }) {
  return (
    <div className="flex items-center justify-between mb-1.5">
      <span className="text-[13.5px] font-bold">{title}</span>
      <span className="text-[10.5px] text-[var(--text-muted)]">Refreshing…</span>
    </div>
  )
}

function CardFooter() {
  return (
    <div className="flex items-center justify-between mt-2.5 pt-2 border-t border-[var(--border-soft)]">
      <span className="flex items-center gap-1.5 text-[10.5px] text-[var(--text-muted)]">
        <span className="w-1.5 h-1.5 rounded-full bg-[var(--accent-positive)]" />
        Updated just now
      </span>
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8"
           strokeLinecap="round" strokeLinejoin="round"
           className="w-[13px] h-[13px] text-[var(--text-muted)]">
        <path d="M12 3v3m0 12v3m9-9h-3M6 12H3m14.5-6.5-2 2m-9 9-2 2m13 0-2-2m-9-9-2-2" />
      </svg>
    </div>
  )
}

export default function InsightsPanel({ data, loading, error }) {
  return (
    <div className="flex flex-col gap-4">
      <div className="flex items-center gap-2">
        <svg viewBox="0 0 24 24" fill="none" stroke="var(--accent-supervisor)" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round" className="w-[15px] h-[15px]">
          <path d="M2 12h3l2-7 4 14 3-10 2 6h6" />
        </svg>
        <p className="text-[15px] font-bold">Live Insights</p>
      </div>

      {error && (
        <div className="glass-panel p-4 text-[12.5px] text-[var(--accent-action)]">
          Couldn't load insights: {error}
        </div>
      )}

      {!error && (
        <>
          {/* Top Suppliers */}
          <div className="glass-panel p-4">
            <PanelHeader title="Top 5 Suppliers" />
            {loading && !data ? (
              <p className="text-[12px] text-[var(--text-muted)]">Loading…</p>
            ) : (
              <>
                <div className="flex justify-between text-[10px] text-[var(--text-muted)] mt-2 mb-1">
                  <span>Supplier</span>
                  <span>Total Sales</span>
                </div>
                <table className="w-full border-collapse">
                  <tbody>
                    {data?.top_suppliers?.map((s, i) => (
                      <tr key={s.supplier}>
                        <td className="py-1 text-[12.5px] text-[var(--text-secondary)]">
                          {i + 1}. {s.supplier}
                        </td>
                        <td className="py-1 text-[12.5px] text-[var(--text-primary)] text-right whitespace-nowrap">
                          ${s.total_sales.toLocaleString()}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </>
            )}
            <CardFooter />
          </div>

          {/* Sales Overview */}
          <div className="glass-panel p-4">
            <PanelHeader title="Sales Overview" />
            {loading && !data ? (
              <p className="text-[12px] text-[var(--text-muted)]">Loading…</p>
            ) : (
              <>
                <Sparkline
                  values={(data?.sales_overview?.trend ?? []).slice(-12).map((t) => t.total)}
                  color="#818cf8"
                />
                <p className="text-[11px] text-[var(--text-muted)] mt-2 mb-0.5">Total Sales</p>
                <p className="text-[24px] font-extrabold">
                  ${data?.sales_overview?.total_sales?.toLocaleString()}
                  {data?.sales_overview?.change_pct != null && (
                    <span
                      className={`text-[12px] font-bold ml-2 ${
                        data.sales_overview.change_pct >= 0
                          ? "text-[var(--accent-positive)]"
                          : "text-[var(--accent-action)]"
                      }`}
                    >
                      {data.sales_overview.change_pct >= 0 ? "▲" : "▼"}{" "}
                      {Math.abs(data.sales_overview.change_pct)}%
                    </span>
                  )}
                </p>
                <p className="text-[11px] text-[var(--text-muted)]">vs previous month</p>
              </>
            )}
            <CardFooter />
          </div>

          {/* Inventory Snapshot */}
          <div className="glass-panel p-4">
            <PanelHeader title="Inventory Snapshot" />
            {loading && !data ? (
              <p className="text-[12px] text-[var(--text-muted)]">Loading…</p>
            ) : (
              <div className="flex justify-between mt-2">
                <div>
                  <div className="text-[11px] text-[var(--text-muted)] mb-1">Products</div>
                  <div className="text-[19px] font-extrabold text-[var(--accent-blue)]">
                    {data?.inventory_snapshot?.active_products}
                  </div>
                  <div className="text-[10.5px] text-[var(--text-secondary)] mt-0.5">Active</div>
                </div>
                <div>
                  <div className="text-[11px] text-[var(--text-muted)] mb-1">Low Stock</div>
                  <div className="text-[19px] font-extrabold text-[var(--accent-sales)]">
                    {data?.inventory_snapshot?.low_stock}
                  </div>
                  <div className="text-[10.5px] text-[var(--text-secondary)] mt-0.5">Items</div>
                </div>
                <div>
                  <div className="text-[11px] text-[var(--text-muted)] mb-1">Categories</div>
                  <div className="text-[19px] font-extrabold text-[var(--accent-positive)]">
                    {data?.inventory_snapshot?.categories}
                  </div>
                  <div className="text-[10.5px] text-[var(--text-secondary)] mt-0.5">Active</div>
                </div>
              </div>
            )}
            <CardFooter />
          </div>
        </>
      )}
    </div>
  )
}
