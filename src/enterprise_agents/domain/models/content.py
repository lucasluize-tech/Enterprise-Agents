"""Content domain models: Topic, VideoScript, ContentPiece and supporting types."""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class ContentStatus(StrEnum):
    DRAFT = "draft"
    RESEARCHED = "researched"
    SCRIPTED = "scripted"
    REPURPOSED = "repurposed"
    SCHEDULED = "scheduled"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class ContentFormat(StrEnum):
    VIDEO_SCRIPT = "video_script"
    YOUTUBE_DESCRIPTION = "youtube_description"
    YOUTUBE_SHORTS_SCRIPT = "youtube_shorts_script"
    EMAIL_NEWSLETTER = "email_newsletter"
    PRINTABLE_PDF = "printable_pdf"
    BLOG_POST = "blog_post"
    SOCIAL_TWITTER = "social_twitter"
    SOCIAL_FACEBOOK = "social_facebook"


class DifficultyLevel(StrEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class SEOKeyword(BaseModel):
    keyword: str
    search_volume: int | None = None
    difficulty_score: float | None = None
    intent: str | None = None
    source: str = "manual"


class Topic(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    title: str
    description: str
    keywords: list[SEOKeyword] = Field(default_factory=list)
    difficulty_level: DifficultyLevel = DifficultyLevel.BEGINNER
    category: str
    estimated_audience_interest: float = 0.0
    source_url: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    metadata: dict[str, str] = Field(default_factory=dict)


class PacingCue(BaseModel):
    timestamp_hint: str
    instruction: str
    visual_callout: str | None = None


class ChapterMarker(BaseModel):
    title: str
    timestamp_hint: str
    description: str


class ScriptSection(BaseModel):
    heading: str
    content: str
    visual_notes: str | None = None
    pacing_cues: list[PacingCue] = Field(default_factory=list)


class VideoScript(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    topic_id: UUID
    title: str
    hook: str
    introduction: str
    chapters: list[ChapterMarker] = Field(default_factory=list)
    body_sections: list[ScriptSection] = Field(default_factory=list)
    conclusion: str
    call_to_action: str
    pacing_cues: list[PacingCue] = Field(default_factory=list)
    estimated_duration_minutes: int = 10
    difficulty_level: DifficultyLevel = DifficultyLevel.BEGINNER
    created_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    version: int = 1


class ContentPiece(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    topic_id: UUID
    script_id: UUID | None = None
    format: ContentFormat
    title: str
    body: str
    status: ContentStatus = ContentStatus.DRAFT
    metadata: dict[str, str] = Field(default_factory=dict)
    seo_keywords: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    published_at: datetime | None = None
    published_url: str | None = None
