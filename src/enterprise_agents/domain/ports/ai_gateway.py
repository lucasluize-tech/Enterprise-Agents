"""AI gateway port interface — abstraction over Claude API."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel, Field


class TokenUsage(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    cache_creation_tokens: int = 0
    estimated_cost_usd: float = 0.0


class AIResponse(BaseModel):
    text: str
    structured_output: dict[str, Any] | None = None
    token_usage: TokenUsage = Field(default_factory=TokenUsage)
    model: str = ""
    stop_reason: str = ""


class IAIGateway(ABC):
    """Port for AI model interactions. All agents use this, never the SDK directly."""

    @abstractmethod
    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        output_schema: type[BaseModel] | None = None,
        max_tokens: int = 16000,
        temperature: float = 1.0,
    ) -> AIResponse: ...

    @abstractmethod
    async def count_tokens(
        self,
        system_prompt: str,
        messages: list[dict[str, Any]],
    ) -> int: ...
