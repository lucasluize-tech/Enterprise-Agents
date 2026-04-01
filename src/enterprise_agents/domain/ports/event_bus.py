"""Event bus port interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Awaitable, Callable

from enterprise_agents.domain.events.base import DomainEvent

EventHandler = Callable[[DomainEvent], Awaitable[None]]


class IEventBus(ABC):
    """Port for event publishing and subscription."""

    @abstractmethod
    async def publish(self, event: DomainEvent) -> None: ...

    @abstractmethod
    async def subscribe(self, event_type: str, handler: EventHandler) -> None: ...

    @abstractmethod
    async def unsubscribe(self, event_type: str, handler: EventHandler) -> None: ...
