"""Calendar domain models: CalendarEntry, PublishingSchedule and supporting types."""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class PublishingPlatform(StrEnum):
    YOUTUBE = "youtube"
    EMAIL = "email"
    BLOG = "blog"
    TWITTER = "twitter"
    FACEBOOK = "facebook"


class CalendarEntryStatus(StrEnum):
    PLANNED = "planned"
    CONTENT_READY = "content_ready"
    SCHEDULED = "scheduled"
    PUBLISHED = "published"
    SKIPPED = "skipped"
    FAILED = "failed"


class CalendarEntry(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    topic_id: UUID | None = None
    content_piece_id: UUID | None = None
    platform: PublishingPlatform
    scheduled_at: datetime
    status: CalendarEntryStatus = CalendarEntryStatus.PLANNED
    notes: str = ""
    priority: int = 5
    tags: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))


class PublishingSchedule(BaseModel):
    youtube_days: list[int] = Field(default_factory=lambda: [1, 4])
    email_days: list[int] = Field(default_factory=lambda: [3])
    blog_days: list[int] = Field(default_factory=lambda: [1, 3, 5])
    social_days: list[int] = Field(default_factory=lambda: [0, 1, 2, 3, 4, 5, 6])
    timezone: str = "America/New_York"
