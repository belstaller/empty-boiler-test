/**
 * Typed API client for the FastAPI backend.
 *
 * All requests go through this module so base-URL and auth headers
 * are managed in a single place.
 */

const BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export interface ApiError {
  detail: string;
}

export async function apiFetch<T>(
  path: string,
  init?: RequestInit,
): Promise<T> {
  const url = `${BASE_URL}/api/v1${path}`;

  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
    ...init,
  });

  if (!response.ok) {
    const body = (await response.json().catch(() => ({}))) as Partial<ApiError>;
    throw new Error(body.detail ?? `HTTP ${response.status}: ${response.statusText}`);
  }

  return response.json() as Promise<T>;
}
