/** Mirrors backend/app/schemas/health.py */
export interface Health {
  status: 'ok' | 'degraded'
  database_connected: boolean
  pgvector_version: string | null
  detail: string | null
}
