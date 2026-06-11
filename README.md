# t

A production-ready full-stack application built with **Python / FastAPI**, **Next.js**, **PostgreSQL**, and **Docker**, structured with **Clean Architecture**.

---

## Table of Contents

1. [Tech Stack](#tech-stack)
2. [Project Structure](#project-structure)
3. [Clean Architecture Layers](#clean-architecture-layers)
4. [Getting Started](#getting-started)
5. [Environment Variables](#environment-variables)
6. [Running with Docker](#running-with-docker)
7. [Development](#development)
8. [Testing](#testing)
9. [Linting & Formatting](#linting--formatting)

---

## Tech Stack

| Layer      | Technology                          |
|------------|-------------------------------------|
| Backend    | Python 3.12, FastAPI, Uvicorn       |
| Frontend   | Next.js 14, TypeScript, Tailwind CSS|
| Database   | PostgreSQL 16, SQLAlchemy 2, Alembic|
| Container  | Docker, Docker Compose              |
| Testing    | Pytest, pytest-asyncio              |
| Linting    | Ruff, Black, ESLint, Prettier       |

---

## Project Structure

```
t/
├── src/
│   ├── domain/             # Entities, Value Objects, Repository Interfaces
│   │   ├── entities/
│   │   ├── value_objects/
│   │   ├── repositories/
│   │   └── services/
│   ├── application/        # Use Cases, DTOs, Application Services
│   │   ├── dtos/
│   │   ├── use_cases/
│   │   └── ports/
│   ├── infrastructure/     # DB, ORM, external adapters
│   │   ├── database/
│   │   ├── repositories/
│   │   └── config/
│   └── interfaces/         # FastAPI routers / controllers
│       ├── api/
│       │   ├── routers/
│       │   └── dependencies/
│       └── main.py
├── frontend/               # Next.js application
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   └── lib/
│   └── ...
├── alembic/                # Database migrations
├── tests/                  # Test suite
├── docker-compose.yml
├── Dockerfile.backend
├── Dockerfile.frontend
└── pyproject.toml
```

---

## Clean Architecture Layers

The project strictly follows **Clean Architecture**. Dependencies only point **inward**.

```
interfaces  ──►  application  ──►  domain
infrastructure  ──►  application  ──►  domain
```

### `src/domain/` — The Core
> **Zero external dependencies.** Pure Python.

Contains the heart of the business:
- **Entities** — Objects with identity and lifecycle (e.g., `User`, `Item`). Entities enforce their own invariants inside constructors.
- **Value Objects** — Immutable objects identified by their value (e.g., `Email`, `UserId`).
- **Repository Interfaces** — Abstract contracts describing *what* persistence operations exist, not *how* they work.
- **Domain Services** — Logic that spans multiple entities and doesn't belong to any single one.

### `src/application/` — Use Cases
> Imports only from `domain/`. No framework code, no DB drivers.

Orchestrates domain objects to fulfil user-facing use cases:
- **Use Cases** — One class per use case with a single `execute(dto)` method (e.g., `CreateUserUseCase`).
- **DTOs** — Plain data-transfer objects for input/output contracts.
- **Ports** — Abstract interfaces for infrastructure services the application needs (e.g., email sender, event bus).

### `src/infrastructure/` — Adapters (Outer Ring)
> Implements interfaces defined in `domain/` and `application/`.

All I/O lives here:
- **SQLAlchemy ORM models** and **Alembic migrations**
- **Repository implementations** — Map DB rows to domain entities
- **Database session factory** — `AsyncSession` management
- **External HTTP clients**, caches, queues

### `src/interfaces/` — Entry Points
> Imports only from `application/`. Thin controllers.

Everything that faces the outside world:
- **FastAPI routers** — Validate HTTP input → call use case → serialise HTTP response
- **Dependency injection wiring** — Assembles use cases with their infrastructure implementations
- **`main.py`** — FastAPI app factory and lifespan management

---

## Getting Started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (recommended) **or**
- Python 3.12+, Node.js 20+, PostgreSQL 16

### Clone & Configure

```bash
# Copy environment template
cp .env.example .env
# Edit .env with your values
```

---

## Environment Variables

| Variable              | Default                              | Description                      |
|-----------------------|--------------------------------------|----------------------------------|
| `DATABASE_URL`        | `postgresql+asyncpg://...`           | Async PostgreSQL connection URL  |
| `DATABASE_URL_SYNC`   | `postgresql://...`                   | Sync URL (Alembic migrations)    |
| `SECRET_KEY`          | *(required)*                         | JWT / session secret             |
| `CORS_ORIGINS`        | `http://localhost:3000`              | Allowed CORS origins             |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000`              | Frontend → Backend API URL       |

---

## Running with Docker

```bash
# Build and start all services (backend, frontend, postgres)
docker compose up --build

# Run in background
docker compose up -d --build

# View logs
docker compose logs -f backend

# Stop
docker compose down

# Destroy volumes (wipe DB)
docker compose down -v
```

Services:

| Service    | URL                    |
|------------|------------------------|
| Backend    | http://localhost:8000  |
| API Docs   | http://localhost:8000/docs |
| Frontend   | http://localhost:3000  |
| PostgreSQL | localhost:5432         |

---

## Development

### Backend (without Docker)

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"

# Run migrations
alembic upgrade head

# Start dev server
uvicorn src.interfaces.main:app --reload --port 8000
```

### Frontend (without Docker)

```bash
cd frontend
npm install
npm run dev   # http://localhost:3000
```

### Database Migrations

```bash
# Auto-generate migration from model changes
alembic revision --autogenerate -m "describe your change"

# Apply migrations
alembic upgrade head

# Rollback one step
alembic downgrade -1
```

---

## Testing

```bash
# Run all tests
pytest

# With coverage
pytest --cov=src --cov-report=term-missing

# Specific layer
pytest tests/unit/domain/
pytest tests/unit/application/
pytest tests/integration/
```

---

## Linting & Formatting

```bash
# Format & lint (Python)
ruff check src/ --fix
black src/

# Type check
mypy src/

# Frontend
cd frontend
npm run lint
npm run format
```
