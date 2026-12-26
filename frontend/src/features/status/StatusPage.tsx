import { useQuery } from '@tanstack/react-query'
import { fetchHealth } from '../../api/health.ts'
import { StatusRow } from './StatusRow.tsx'

const REFRESH_MS = 5000

export function StatusPage() {
  const { data, isPending, isError } = useQuery({
    queryKey: ['health'],
    queryFn: ({ signal }) => fetchHealth(signal),
    refetchInterval: REFRESH_MS,
    retry: false,
  })

  // After a failed refresh React Query keeps the last good data, so check isError first.
  const health = isError ? undefined : data
  const help = isError
    ? 'Cannot reach the API. From backend, run: .venv\\Scripts\\uvicorn app.main:app --reload'
    : health?.detail

  return (
    <section>
      <h1 className="text-2xl font-semibold">System status</h1>
      <p className="mt-1 text-slate-600">Every part the app needs, checked every 5 seconds.</p>

      {isPending ? (
        <p className="mt-6 text-slate-500">Checking…</p>
      ) : (
        <ul className="mt-6 divide-y divide-slate-200 rounded-lg border border-slate-200 bg-white">
          <StatusRow name="API" ready={!isError} value={isError ? 'Not reachable' : 'Running'} />
          <StatusRow
            name="PostgreSQL"
            ready={health?.database_connected ?? false}
            value={health ? (health.database_connected ? 'Connected' : 'Not connected') : 'Unknown'}
          />
          <StatusRow
            name="pgvector"
            ready={Boolean(health?.pgvector_version)}
            value={
              health?.pgvector_version
                ? `Version ${health.pgvector_version}`
                : health?.database_connected
                  ? 'Not enabled'
                  : 'Unknown'
            }
          />
        </ul>
      )}

      {help && (
        <p role="status" className="mt-4 rounded-lg bg-amber-50 px-4 py-3 text-sm text-amber-900">
          {help}
        </p>
      )}
    </section>
  )
}
