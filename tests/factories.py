"""Test data factories for creating domain objects."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import uuid4

from enterprise_agents.domain.models.calendar import (
    CalendarEntry,
    CalendarEntryStatus,
    PublishingPlatform,
)
from enterprise_agents.domain.models.content import (
    ChapterMarker,
    ContentFormat,
    ContentPiece,
    ContentStatus,
    DifficultyLevel,
    PacingCue,
    ScriptSection,
    SEOKeyword,
    Topic,
    VideoScript,
)
from enterprise_agents.domain.models.engagement import (
    CommentSentiment,
    DraftResponse,
    FAQPattern,
    YouTubeComment,
)


def make_topic(**overrides: object) -> Topic:
    """Create a Topic with sensible defaults."""
    defaults: dict[str, object] = {
        "title": "How to Video Call on iPhone for Seniors",
        "description": "Step-by-step guide for FaceTime and Zoom",
        "category": "video_calling",
        "difficulty_level": DifficultyLevel.BEGINNER,
        "keywords": [SEOKeyword(keyword="video call seniors", search_volume=8100)],
    }
    defaults.update(overrides)
    return Topic(**defaults)  # type: ignore[arg-type]


def make_video_script(topic: Topic | None = None, **overrides: object) -> VideoScript:
    """Create a VideoScript with sensible defaults."""
    if topic is None:
        topic = make_topic()
    defaults: dict[str, object] = {
        "topic_id": topic.id,
        "title": "How to Video Call — Complete Guide",
        "hook": "Ever wanted to see your grandchildren's faces while you chat?",
        "introduction": "In today's tutorial, we'll learn video calling step by step.",
        "chapters": [
            ChapterMarker(title="Getting Started", timestamp_hint="00:00", description="Setup"),
            ChapterMarker(title="Making a Call", timestamp_hint="03:00", description="Dial"),
        ],
        "body_sections": [
            ScriptSection(
                heading="Step 1: Open FaceTime",
                content="Look for the green icon on your home screen.",
                pacing_cues=[PacingCue(timestamp_hint="01:00", instruction="PAUSE for viewer")],
            ),
        ],
        "conclusion": "Now you know how to video call!",
        "call_to_action": "Subscribe for more easy tech tips.",
        "estimated_duration_minutes": 12,
    }
    defaults.update(overrides)
    return VideoScript(**defaults)  # type: ignore[arg-type]


def make_content_piece(
    topic: Topic | None = None,
    fmt: ContentFormat = ContentFormat.BLOG_POST,
    **overrides: object,
) -> ContentPiece:
    """Create a ContentPiece with sensible defaults."""
    if topic is None:
        topic = make_topic()
    defaults: dict[str, object] = {
        "topic_id": topic.id,
        "format": fmt,
        "title": f"Blog: {topic.title}",
        "body": "Full blog post content here...",
        "status": ContentStatus.DRAFT,
    }
    defaults.update(overrides)
    return ContentPiece(**defaults)  # type: ignore[arg-type]


def make_calendar_entry(
    platform: PublishingPlatform = PublishingPlatform.YOUTUBE,
    **overrides: object,
) -> CalendarEntry:
    """Create a CalendarEntry with sensible defaults."""
    defaults: dict[str, object] = {
        "platform": platform,
        "scheduled_at": datetime(2026, 4, 7, 10, 0, tzinfo=UTC),
        "status": CalendarEntryStatus.PLANNED,
        "priority": 3,
    }
    defaults.update(overrides)
    return CalendarEntry(**defaults)  # type: ignore[arg-type]


def make_youtube_comment(**overrides: object) -> YouTubeComment:
    """Create a YouTubeComment with sensible defaults."""
    defaults: dict[str, object] = {
        "external_id": f"yt-{uuid4().hex[:8]}",
        "video_id": "dQw4w9WgXcQ",
        "author": "SeniorTechLearner",
        "text": "How do I make the text bigger on my phone?",
        "sentiment": CommentSentiment.QUESTION,
        "published_at": datetime.now(tz=UTC),
    }
    defaults.update(overrides)
    return YouTubeComment(**defaults)  # type: ignore[arg-type]


def make_faq_pattern(**overrides: object) -> FAQPattern:
    """Create a FAQPattern with sensible defaults."""
    defaults: dict[str, object] = {
        "question_pattern": "How do I increase font size?",
        "frequency": 12,
        "representative_comments": [
            "How to make text bigger?",
            "Can't read the small text",
        ],
        "could_be_video_topic": True,
    }
    defaults.update(overrides)
    return FAQPattern(**defaults)  # type: ignore[arg-type]


def make_draft_response(
    comment: YouTubeComment | None = None, **overrides: object
) -> DraftResponse:
    """Create a DraftResponse with sensible defaults."""
    if comment is None:
        comment = make_youtube_comment()
    defaults: dict[str, object] = {
        "comment_id": comment.id,
        "response_text": "Great question! Go to Settings > Display > Font Size.",
        "tone": "warm_and_patient",
    }
    defaults.update(overrides)
    return DraftResponse(**defaults)  # type: ignore[arg-type]
