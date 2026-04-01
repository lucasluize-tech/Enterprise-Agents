"""Engagement domain models: YouTubeComment, FAQPattern, DraftResponse."""

from __future__ import annotations

from datetime import UTC, datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class CommentSentiment(StrEnum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    QUESTION = "question"
    CONFUSED = "confused"


class YouTubeComment(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    external_id: str
    video_id: str
    author: str
    text: str
    sentiment: CommentSentiment | None = None
    is_reply: bool = False
    parent_comment_id: str | None = None
    published_at: datetime
    fetched_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))


class FAQPattern(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    question_pattern: str
    frequency: int = 1
    representative_comments: list[str] = Field(default_factory=list)
    suggested_response: str | None = None
    could_be_video_topic: bool = False
    first_seen: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
    last_seen: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))


class DraftResponse(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    comment_id: UUID
    response_text: str
    tone: str = "warm_and_patient"
    approved: bool = False
    created_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))
