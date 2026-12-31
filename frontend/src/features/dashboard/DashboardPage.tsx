import { useArticles } from '../news/useArticles'

export default function DashboardPage() {
  const { data, isLoading, isError } = useArticles(10, 0)

  return (
    <div>
      <h1 className="mb-6 text-2xl font-semibold">Dashboard</h1>

      {isLoading && <p className="text-slate-500">Loading articles...</p>}

      {isError && (
        <p className="rounded border border-red-200 bg-red-50 p-3 text-red-700">
          Could not load articles. Is the backend running?
        </p>
      )}

      {data && (
        <>
          <div className="mb-6 w-48 rounded border border-slate-200 bg-white p-4">
            <div className="text-sm text-slate-500">Total articles</div>
            <div className="text-3xl font-bold">{data.total}</div>
          </div>

          <h2 className="mb-3 text-lg font-semibold">Recent articles</h2>
          {data.items.length === 0 ? (
            <p className="text-slate-500">
              No articles yet. Articles appear here once ingestion is built.
            </p>
          ) : (
            <ul className="space-y-3">
              {data.items.map((article) => (
                <li
                  key={article.id}
                  className="rounded border border-slate-200 bg-white p-4"
                >
                  <a
                    href={article.canonical_url}
                    target="_blank"
                    rel="noreferrer"
                    className="font-medium text-blue-700 hover:underline"
                  >
                    {article.title}
                  </a>
                  <div className="mt-1 text-sm text-slate-500">
                    {article.source_name}
                  </div>
                </li>
              ))}
            </ul>
          )}
        </>
      )}
    </div>
  )
}