# Enterprise Agents — Tech for Seniors Content Agency

## Project Overview

Automated content generation, publication, and engagement agency for "Tech for Seniors" content.
AI agents (powered by Claude) research topics, generate video scripts, repurpose content across formats,
schedule publication, manage engagement, and track analytics.

## Architecture

- **Clean Architecture / Hexagonal**: domain layer (models, events, ports) has zero external deps.
  Adapters implement the ports. Agents sit between domain and adapters.
- **Orchestrator-Worker pattern**: Opus decomposes tasks → Sonnet workers execute → Haiku validates.
  Workers write results to DB/filesystem, NOT back through orchestrator context.
- **Event-driven**: agents communicate via Redis Pub/Sub + Streams. Events in `domain/events/`.
- **API-first**: FastAPI backend at `api/`. All mutations go through REST endpoints.

## Tech Stack

- Python 3.12+ with strict typing (mypy strict mode)
- FastAPI + Uvicorn
- SQLAlchemy 2.0 (async) + Alembic for PostgreSQL
- Redis for caching, event bus, task queue
- Pydantic v2 for all data models
- Anthropic SDK (`anthropic`) for Claude API
- pytest + pytest-asyncio + testcontainers for testing
- Lightpanda (headless browser) for E2E tests
- Ruff for linting, mypy for type checking
- structlog + OpenTelemetry + Langfuse for observability
- Docker + docker-compose for local dev

## Key Directories

- `src/enterprise_agents/domain/` — Pure domain: models, events, port interfaces. NO imports from adapters.
- `src/enterprise_agents/agents/` — Agent implementations. Each agent has its own subdirectory.
- `src/enterprise_agents/adapters/` — External service implementations (DB, Redis, Claude, YouTube, etc.)
- `src/enterprise_agents/api/` — FastAPI routes, schemas, middleware, dependency injection.
- `config/` — YAML configuration files for agents and logging.
- `tests/` — Organized as unit/, integration/, e2e/, security/.

## Coding Conventions

- All domain models are Pydantic BaseModel subclasses.
- All port interfaces are abstract base classes in `domain/ports/`.
- Agent code never imports from `adapters/` directly — always via port interfaces.
- Use `StrEnum` for all enumerations.
- Use `UUID` for all entity IDs, generated via `uuid4()`.
- All async code uses `async/await`. No synchronous database calls.
- Type hints on ALL function signatures. No `Any` except in generic containers.

## Claude API Usage

- Client: `anthropic.AsyncAnthropic()` (reads ANTHROPIC_API_KEY from env)
- Workers: `claude-sonnet-4-6` ($3/$15 per MTok)
- Orchestrator: `claude-opus-4-6` ($5/$25 per MTok)
- Quality gates: `claude-haiku-4-5` ($1/$5 per MTok)
- Structured output: `output_config` with JSON schema for typed responses
- Prompt caching: `cache_control={"type": "ephemeral"}` on system prompts
- Token counting: `client.messages.count_tokens()` before every call (free)
- Context limit: 50% of model max per call (100k Sonnet, 500k Opus)
- Error handling: catch `anthropic.RateLimitError`, `anthropic.APIStatusError`; SDK auto-retries

## Development Cycle (Per Task)

1. Write ALL failing tests first (unit + integration + E2E + security)
2. Implement minimum code to pass tests
3. Run full test suite → all must pass
4. Optimize (performance, token usage, cost)
5. Run full test suite → all must pass
6. Security check (prompt injection tests, pip-audit)
7. Fix any security issues
8. Run full test suite → all must pass
9. CI must be GREEN before merge

## Running Locally

```bash
docker-compose up -d                    # PostgreSQL + Redis
uv sync --all-extras                    # Install deps
alembic upgrade head                    # Apply migrations
uv run uvicorn enterprise_agents.main:create_app --factory --reload
```

## Testing

```bash
uv run pytest tests/unit -v --cov --cov-fail-under=85    # Fast, no I/O
uv run pytest tests/integration -v                        # Needs Docker (testcontainers)
uv run pytest tests/e2e -v                                # Needs Lightpanda + running app
uv run pytest tests/security -v                           # Security validation
```

## Linting & Type Checking

```bash
uv run ruff check .                     # Lint
uv run ruff format --check .            # Format check
uv run mypy src/ --strict               # Type check
```

## Environment Variables

- `ANTHROPIC_API_KEY` — Required. Claude API key.
- `DATABASE_URL` — PostgreSQL connection (default: local docker)
- `REDIS_URL` — Redis connection (default: redis://localhost:6379/0)
- `LOG_LEVEL` — INFO, DEBUG, WARNING, ERROR
- `ENVIRONMENT` — development / staging / production

## Common Tasks

- Add a new agent: create subdirectory in `agents/`, implement `BaseAgent._run()`, register in `registry.py`
- Add a new event: define in `domain/events/`, add handler in consuming agent
- Add a new API route: create in `api/routes/`, add schemas in `api/schemas/`, wire in `main.py`
- Add a new adapter: implement the port interface, register in `api/dependencies.py`
