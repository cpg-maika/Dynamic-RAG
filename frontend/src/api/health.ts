import type { Health } from '../types/health.ts'
import { getJson } from './client.ts'

export function fetchHealth(signal?: AbortSignal): Promise<Health> {
  return getJson<Health>('/health', signal)
}
