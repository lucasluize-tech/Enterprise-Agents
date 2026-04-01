"""Tests for content domain models — written FIRST per TDD cycle."""

from datetime import UTC, datetime
from uuid import UUID

import pytest
from pydantic import ValidationError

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

# === ContentStatus enum ===


class TestContentStatus:
    def test_all_statuses_exist(self) -> None:
        expected = {
            "draft",
            "researched",
            "scripted",
            "repurposed",
            "scheduled",
            "published",
            "archived",
        }
        assert {s.value for s in ContentStatus} == expected

    def test_status_is_string(self) -> None:
        assert ContentStatus.DRAFT == "draft"
        assert isinstance(ContentStatus.DRAFT, str)


# === ContentFormat enum ===


class TestContentFormat:
    def test_all_formats_exist(self) -> None:
        expected = {
            "video_script",
            "youtube_description",
            "youtube_shorts_script",
            "email_newsletter",
            "printable_pdf",
            "blog_post",
            "social_twitter",
            "social_facebook",
        }
        assert {f.value for f in ContentFormat} == expected


# === DifficultyLevel enum ===


class TestDifficultyLevel:
    def test_levels(self) -> None:
        assert DifficultyLevel.BEGINNER == "beginner"
        assert DifficultyLevel.INTERMEDIATE == "intermediate"
        assert DifficultyLevel.ADVANCED == "advanced"


# === SEOKeyword ===


class TestSEOKeyword:
    def test_minimal_creation(self) -> None:
        kw = SEOKeyword(keyword="how to video call on iPhone")
        assert kw.keyword == "how to video call on iPhone"
        assert kw.search_volume is None
        assert kw.difficulty_score is None
        assert kw.source == "manual"

    def test_full_creation(self) -> None:
        kw = SEOKeyword(
            keyword="best tablet for seniors",
            search_volume=12000,
            difficulty_score=0.45,
            intent="commercial",
            source="dataforseo",
        )
        assert kw.search_volume == 12000
        assert kw.difficulty_score == 0.45
        assert kw.intent == "commercial"

    def test_difficulty_score_bounds(self) -> None:
        # Valid at boundaries
        kw_low = SEOKeyword(keyword="test", difficulty_score=0.0)
        assert kw_low.difficulty_score == 0.0
        kw_high = SEOKeyword(keyword="test", difficulty_score=1.0)
        assert kw_high.difficulty_score == 1.0


# === Topic ===


class TestTopic:
    def test_default_fields(self) -> None:
        topic = Topic(
            title="How to Video Call",
            description="Learn video calling",
            category="video_calling",
        )
        assert isinstance(topic.id, UUID)
        assert topic.difficulty_level == DifficultyLevel.BEGINNER
        assert topic.estimated_audience_interest == 0.0
        assert topic.keywords == []
        assert topic.metadata == {}
        assert isinstance(topic.created_at, datetime)

    def test_with_keywords(self) -> None:
        kw = SEOKeyword(keyword="video call seniors")
        topic = Topic(
            title="Video Calling Guide",
            description="Guide for seniors",
            category="video_calling",
            keywords=[kw],
        )
        assert len(topic.keywords) == 1
        assert topic.keywords[0].keyword == "video call seniors"

    def test_requires_title(self) -> None:
        with pytest.raises(ValidationError):
            Topic(description="missing title", category="test")  # type: ignore[call-arg]

    def test_requires_description(self) -> None:
        with pytest.raises(ValidationError):
            Topic(title="test", category="test")  # type: ignore[call-arg]

    def test_requires_category(self) -> None:
        with pytest.raises(ValidationError):
            Topic(title="test", description="test")  # type: ignore[call-arg]

    def test_unique_ids(self) -> None:
        t1 = Topic(title="A", description="B", category="C")
        t2 = Topic(title="A", description="B", category="C")
        assert t1.id != t2.id


# === PacingCue ===


class TestPacingCue:
    def test_creation(self) -> None:
        cue = PacingCue(timestamp_hint="02:30", instruction="PAUSE - let viewer follow along")
        assert cue.timestamp_hint == "02:30"
        assert cue.visual_callout is None

    def test_with_visual_callout(self) -> None:
        cue = PacingCue(
            timestamp_hint="01:00",
            instruction="Show button",
            visual_callout="LARGE TEXT: Tap the green button",
        )
        assert cue.visual_callout is not None


# === ChapterMarker ===


class TestChapterMarker:
    def test_creation(self) -> None:
        ch = ChapterMarker(title="Introduction", timestamp_hint="00:00", description="Welcome")
        assert ch.title == "Introduction"


# === ScriptSection ===


class TestScriptSection:
    def test_creation(self) -> None:
        section = ScriptSection(heading="Step 1", content="Open your phone settings.")
        assert section.visual_notes is None
        assert section.pacing_cues == []

    def test_with_pacing_cues(self) -> None:
        cue = PacingCue(timestamp_hint="03:00", instruction="Wait")
        section = ScriptSection(heading="Step 2", content="Tap WiFi", pacing_cues=[cue])
        assert len(section.pacing_cues) == 1


# === VideoScript ===


class TestVideoScript:
    def test_default_fields(self) -> None:
        script = VideoScript(
            topic_id=Topic(title="T", description="D", category="C").id,
            title="Test Script",
            hook="Did you know...",
            introduction="Welcome!",
            conclusion="That's it!",
            call_to_action="Subscribe!",
        )
        assert isinstance(script.id, UUID)
        assert script.estimated_duration_minutes == 10
        assert script.difficulty_level == DifficultyLevel.BEGINNER
        assert script.version == 1
        assert script.chapters == []
        assert script.body_sections == []

    def test_requires_core_fields(self) -> None:
        with pytest.raises(ValidationError):
            VideoScript(title="Incomplete")  # type: ignore[call-arg]


# === ContentPiece ===


class TestContentPiece:
    def test_default_fields(self) -> None:
        topic = Topic(title="T", description="D", category="C")
        piece = ContentPiece(
            topic_id=topic.id,
            format=ContentFormat.BLOG_POST,
            title="Blog Title",
            body="Blog body content",
        )
        assert piece.status == ContentStatus.DRAFT
        assert piece.published_at is None
        assert piece.published_url is None
        assert piece.seo_keywords == []
        assert piece.metadata == {}

    def test_all_formats_assignable(self) -> None:
        topic = Topic(title="T", description="D", category="C")
        for fmt in ContentFormat:
            piece = ContentPiece(
                topic_id=topic.id,
                format=fmt,
                title=f"Title for {fmt}",
                body="Body",
            )
            assert piece.format == fmt

    def test_status_transitions(self) -> None:
        topic = Topic(title="T", description="D", category="C")
        piece = ContentPiece(
            topic_id=topic.id,
            format=ContentFormat.BLOG_POST,
            title="Title",
            body="Body",
            status=ContentStatus.PUBLISHED,
            published_at=datetime.now(tz=UTC),
            published_url="https://example.com/post",
        )
        assert piece.status == ContentStatus.PUBLISHED
        assert piece.published_url is not None
