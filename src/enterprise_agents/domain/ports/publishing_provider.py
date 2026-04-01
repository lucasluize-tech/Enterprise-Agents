"""Publishing provider port interfaces."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class IPublishingProvider(ABC):
    """Base port for all publishing adapters."""

    @abstractmethod
    async def publish(
        self,
        title: str,
        body: str,
        metadata: dict[str, Any],
    ) -> str: ...

    @abstractmethod
    async def get_status(self, external_id: str) -> str: ...


class IYouTubePublisher(IPublishingProvider):
    """YouTube-specific publishing operations."""

    @abstractmethod
    async def update_metadata(
        self,
        video_id: str,
        title: str,
        description: str,
        tags: list[str],
    ) -> None: ...


class IEmailPublisher(IPublishingProvider):
    """Email newsletter publishing."""

    @abstractmethod
    async def send_newsletter(
        self,
        subject: str,
        html_content: str,
        recipient_list_id: str,
    ) -> str: ...


class ISocialPublisher(IPublishingProvider):
    """Social media publishing (unified API)."""

    @abstractmethod
    async def post_to_platforms(
        self,
        content: str,
        platforms: list[str],
        media_urls: list[str] | None = None,
        schedule_at: str | None = None,
    ) -> dict[str, str]: ...
