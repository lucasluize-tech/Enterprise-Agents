"""Shared test fixtures — testcontainers for integration, Lightpanda for E2E."""

from __future__ import annotations

from unittest.mock import AsyncMock

import pytest

from enterprise_agents.domain.ports.ai_gateway import AIResponse, IAIGateway, TokenUsage
from enterprise_agents.domain.ports.event_bus import IEventBus

# === Unit test fixtures (no I/O) ===


@pytest.fixture
def mock_ai_gateway() -> AsyncMock:
    """Mock AI gateway for unit tests."""
    gateway = AsyncMock(spec=IAIGateway)
    gateway.generate.return_value = AIResponse(
        text='{"result": "mocked"}',
        token_usage=TokenUsage(input_tokens=100, output_tokens=50, estimated_cost_usd=0.001),
        model="claude-sonnet-4-6",
        stop_reason="end_turn",
    )
    gateway.count_tokens.return_value = 500
    return gateway


@pytest.fixture
def mock_event_bus() -> AsyncMock:
    """Mock event bus for unit tests."""
    bus = AsyncMock(spec=IEventBus)
    return bus


# === Integration test fixtures (real DB/Redis via testcontainers) ===
# These are only loaded when running integration tests.
# Testcontainers auto-starts PostgreSQL and Redis in Docker.


@pytest.fixture(scope="session")
def _integration_check() -> None:
    """Skip integration tests if Docker is not available."""
    import shutil

    if not shutil.which("docker"):
        pytest.skip("Docker not available — skipping integration tests")


# === E2E test fixtures (Lightpanda headless browser) ===
# Lightpanda must be installed separately: see CLAUDE.md


@pytest.fixture(scope="session")
def _e2e_check() -> None:
    """Skip E2E tests if Lightpanda is not available."""
    import shutil

    if not shutil.which("lightpanda"):
        pytest.skip("Lightpanda not installed — skipping E2E tests")
