<div align="center">
  <h1 align="center">Enterprise Agents</h1>
  <h3>An automated content agency platform for the Tech for Seniors niche.</h3>
</div>

<br/>

<div align="center">
  <a href="https://github.com/lucasluize-tech/Enterprise-Agents/stargazers"><img alt="GitHub Repo stars" src="https://img.shields.io/github/stars/lucasluize-tech/Enterprise-Agents"></a>
  <a href="https://github.com/lucasluize-tech/Enterprise-Agents/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/badge/license-MIT-blue"></a>
  <a href="https://github.com/lucasluize-tech/Enterprise-Agents/actions"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/lucasluize-tech/Enterprise-Agents/ci.yml"></a>
</div>

<br/>

AI-powered content generation, publication, and engagement agency. Uses Claude to research topics, generate video scripts, repurpose content across formats, schedule publication, manage audience engagement, and track analytics — all through an event-driven multi-agent pipeline.

## Architecture

```
POST /api/v1/agents/pipeline/run
  │
  ▼
ContentResearchAgent → SEO keywords, trending topics
  │
  ▼
ScriptGenerationAgent → Senior-friendly video scripts with pacing cues
  │
  ▼
MultiFormatRepurposerAgent → Blog, newsletter, PDF guide, social posts, YouTube Shorts
  │
  ▼
ContentCalendarAgent → AI-driven scheduling across platforms
  │
  ▼
PublishingAgent → YouTube, email (Resend), social media (Late.dev)
  │
  ▼
EngagementAgent → Comment analysis, FAQ detection, response drafts
```

**Design Pattern:** Clean Architecture (Hexagonal / Ports & Adapters) with event-driven agent communication via Redis Pub/Sub + Streams.

**Agent Orchestration:** Orchestrator-Worker pattern — Opus decomposes tasks, Sonnet workers execute, Haiku quality gates validate output between stages.

## Features

- **6 AI Agents:** Research, Script Generation, Multi-Format Repurposer, Calendar, Publishing, Engagement
- **Quality Gates:** Per-dimension scoring (accuracy, SEO, readability, completeness, brand voice) with auto-approve/retry/escalate
- **Cost Tracking:** Pre-run estimates, per-agent token tracking, budget caps with alerts (~$0.29/article)
- **Context Management:** 50% window cap enforcement, free token counting, Haiku compression at handoffs
- **Event-Driven:** Agents communicate via domain events — loose coupling, full pipeline observability
- **Observability:** structlog + OpenTelemetry + Langfuse + Prometheus/Grafana
- **Security:** Prompt injection guard, rate limiting, pip-audit, trivy, garak LLM vulnerability scanning
- **API-First:** FastAPI REST endpoints for all operations

## Tech Stack

- [Python 3.12+](https://www.python.org/) — Language
- [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/) — API framework
- [Anthropic SDK](https://docs.anthropic.com/en/api/) — Claude AI (Opus, Sonnet, Haiku)
- [SQLAlchemy 2.0](https://www.sqlalchemy.org/) + [Alembic](https://alembic.sqlalchemy.org/) — PostgreSQL ORM + migrations
- [Redis](https://redis.io/) — Cache, event bus (Pub/Sub + Streams), task queue
- [Pydantic v2](https://docs.pydantic.dev/) — Data validation and settings
- [structlog](https://www.structlog.org/) + [OpenTelemetry](https://opentelemetry.io/) — Observability
- [pytest](https://docs.pytest.org/) + [testcontainers](https://testcontainers.com/) — Testing (TDD)
- [Lightpanda](https://lightpanda.io/) — E2E headless browser (11x faster than Chrome)
- [Ruff](https://docs.astral.sh/ruff/) — Linting & formatting
- [mypy](https://mypy-lang.org/) — Strict type checking
- [Docker](https://www.docker.com/) — Container orchestration
- [uv](https://docs.astral.sh/uv/) — Package management

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)
- [Docker](https://www.docker.com/) (for PostgreSQL + Redis)

### Setup

```shell
git clone https://github.com/lucasluize-tech/Enterprise-Agents.git
cd Enterprise-Agents
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY

uv sync --all-extras
docker-compose up -d
alembic upgrade head
uv run uvicorn enterprise_agents.main:create_app --factory --reload
```

### Running Tests

```shell
# Unit tests (fast, no I/O)
uv run pytest tests/unit/ -v --cov --cov-fail-under=85

# Integration tests (needs Docker — testcontainers auto-starts PostgreSQL + Redis)
uv run pytest tests/integration/ -v

# E2E tests (needs Lightpanda + running app)
uv run pytest tests/e2e/ -v

# Security tests
uv run pytest tests/security/ -v
```

### Linting & Type Checking

```shell
uv run ruff check .
uv run ruff format --check .
uv run mypy src/ --strict
```

## Project Structure

```
Enterprise_Agents/
├── src/enterprise_agents/
│   ├── domain/
│   │   ├── models/          # Pydantic domain models (Topic, VideoScript, ContentPiece, etc.)
│   │   ├── events/          # Domain events (TopicResearched, ScriptGenerated, etc.)
│   │   ├── ports/           # Abstract interfaces (IAIGateway, IEventBus, repositories)
│   │   └── services/        # Pipeline orchestration
│   ├── agents/              # AI agent implementations (research, script, repurposer, etc.)
│   ├── adapters/            # External service implementations (Claude, PostgreSQL, Redis, YouTube)
│   ├── api/                 # FastAPI routes, schemas, middleware, security
│   └── observability/       # Logging, metrics, tracing
├── tests/                   # 65+ tests, 88% coverage (unit, integration, e2e, security)
├── config/                  # YAML agent configurations
├── .github/workflows/       # CI pipeline (lint → type-check → test → security → docker)
└── docker-compose.yml       # PostgreSQL, Redis, Prometheus, Grafana
```

## Development Cycle

Every task follows a strict TDD cycle:

```
Write failing tests → Implement → Test → Optimize → Test → Security check → Test → CI green → Done
```

CI pipeline: `ruff → mypy --strict → unit tests (85%+ coverage) → integration tests → security scan → docker build`

## Roadmap

- [x] **Sprint 1:** Foundation — domain models, events, ports, test infrastructure
- [ ] **Sprint 2:** Core Infrastructure — SQLAlchemy ORM, Alembic, event bus, FastAPI app
- [ ] **Sprint 3:** AI Gateway + First Agent — Claude integration, BaseAgent, Research Agent
- [ ] **Sprint 4:** Content Pipeline — Script Generation, Repurposer, Pipeline Service
- [ ] **Sprint 5:** Scheduling + Publishing — Calendar, YouTube, Email, Social adapters
- [ ] **Sprint 6:** Engagement + Analytics — Comment analysis, FAQ detection, cost dashboard
- [ ] **Sprint 7:** Hardening — E2E tests, security audit, performance optimization

## Contributing

Fork the repository, make your changes, and open a pull request. Ensure all checks pass:

```shell
uv run ruff check . && uv run ruff format --check . && uv run mypy src/ --strict && uv run pytest tests/unit/ -v --cov-fail-under=85
```

## License

MIT
