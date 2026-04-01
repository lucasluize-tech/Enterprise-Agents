"""Repository port interfaces for persistence."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from uuid import UUID

from enterprise_agents.domain.models.calendar import CalendarEntry
from enterprise_agents.domain.models.content import ContentPiece, Topic, VideoScript
from enterprise_agents.domain.models.engagement import DraftResponse, FAQPattern, YouTubeComment


class IContentRepository(ABC):
    """Port for content persistence operations."""

    @abstractmethod
    async def save_topic(self, topic: Topic) -> None: ...

    @abstractmethod
    async def get_topic(self, topic_id: UUID) -> Topic | None: ...

    @abstractmethod
    async def list_topics(
        self,
        category: str | None = None,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[Topic]: ...

    @abstractmethod
    async def save_script(self, script: VideoScript) -> None: ...

    @abstractmethod
    async def get_script(self, script_id: UUID) -> VideoScript | None: ...

    @abstractmethod
    async def save_content_piece(self, piece: ContentPiece) -> None: ...

    @abstractmethod
    async def get_content_piece(self, piece_id: UUID) -> ContentPiece | None: ...

    @abstractmethod
    async def list_content_pieces(
        self,
        topic_id: UUID | None = None,
        format_filter: str | None = None,
        status: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[ContentPiece]: ...

    @abstractmethod
    async def update_content_piece_status(
        self, piece_id: UUID, status: str, published_url: str | None = None
    ) -> None: ...


class ICalendarRepository(ABC):
    """Port for calendar persistence operations."""

    @abstractmethod
    async def save_entry(self, entry: CalendarEntry) -> None: ...

    @abstractmethod
    async def get_entry(self, entry_id: UUID) -> CalendarEntry | None: ...

    @abstractmethod
    async def list_entries(
        self,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
        platform: str | None = None,
        status: str | None = None,
        limit: int = 50,
    ) -> list[CalendarEntry]: ...

    @abstractmethod
    async def update_entry_status(self, entry_id: UUID, status: str) -> None: ...

    @abstractmethod
    async def delete_entry(self, entry_id: UUID) -> None: ...


class IEngagementRepository(ABC):
    """Port for engagement data persistence."""

    @abstractmethod
    async def save_comment(self, comment: YouTubeComment) -> None: ...

    @abstractmethod
    async def list_comments(
        self,
        video_id: str | None = None,
        sentiment: str | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[YouTubeComment]: ...

    @abstractmethod
    async def save_faq_pattern(self, faq: FAQPattern) -> None: ...

    @abstractmethod
    async def list_faq_patterns(self, limit: int = 50) -> list[FAQPattern]: ...

    @abstractmethod
    async def save_draft_response(self, draft: DraftResponse) -> None: ...

    @abstractmethod
    async def list_draft_responses(
        self, approved: bool | None = None, limit: int = 50
    ) -> list[DraftResponse]: ...

    @abstractmethod
    async def approve_draft(self, draft_id: UUID) -> None: ...
