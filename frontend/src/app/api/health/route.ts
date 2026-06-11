import { NextResponse } from "next/server";

/**
 * GET /api/health
 * Liveness probe for the Next.js container.
 */
export async function GET() {
  return NextResponse.json({ status: "ok", service: "frontend" });
}
