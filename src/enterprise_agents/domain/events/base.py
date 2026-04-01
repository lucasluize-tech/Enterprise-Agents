"""Base domain event class."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class DomainEvent(BaseModel):
    """Base class for all domain events."""

    model_config = {"frozen": True}

    event_id: UUID = Field(default_factory=uuid4)
    event_type: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    correlation_id: str = ""
    source_agent: str = ""
    payload: dict[str, Any]
