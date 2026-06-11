import Link from "next/link";

export default function HomePage() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center px-4 py-16">
      <div className="text-center max-w-2xl">
        {/* Heading */}
        <h1 className="text-5xl font-bold tracking-tight text-slate-900 mb-4">
          Welcome to <span className="text-brand-500">t</span>
        </h1>
        <p className="text-lg text-slate-600 mb-10">
          A production-ready full-stack application built with{" "}
          <strong>FastAPI</strong>, <strong>Next.js</strong>,{" "}
          <strong>PostgreSQL</strong>, and <strong>Clean Architecture</strong>.
        </p>

        {/* Action buttons */}
        <div className="flex flex-wrap gap-4 justify-center mb-16">
          <Link
            href="/users"
            className="rounded-lg bg-brand-500 px-6 py-3 text-white font-semibold hover:bg-sky-600 transition-colors"
          >
            Browse Users
          </Link>
          <a
            href={`${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}/docs`}
            target="_blank"
            rel="noopener noreferrer"
            className="rounded-lg border border-slate-300 px-6 py-3 text-slate-700 font-semibold hover:bg-slate-100 transition-colors"
          >
            API Docs →
          </a>
        </div>

        {/* Architecture cards */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-left">
          {layers.map((layer) => (
            <div
              key={layer.name}
              className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <h2 className="text-sm font-mono font-semibold text-brand-500 mb-1">
                {layer.path}
              </h2>
              <p className="text-sm text-slate-600">{layer.description}</p>
            </div>
          ))}
        </div>
      </div>
    </main>
  );
}

const layers = [
  {
    name: "domain",
    path: "src/domain/",
    description: "Entities, Value Objects, Repository Interfaces — zero external dependencies.",
  },
  {
    name: "application",
    path: "src/application/",
    description: "Use Cases and DTOs — orchestrates domain objects, no framework code.",
  },
  {
    name: "infrastructure",
    path: "src/infrastructure/",
    description: "SQLAlchemy, PostgreSQL, external HTTP clients — all I/O lives here.",
  },
  {
    name: "interfaces",
    path: "src/interfaces/",
    description: "FastAPI routers — thin controllers that call use cases and return responses.",
  },
];
