"""Tests for test factories — verify they produce valid domain objects."""

from enterprise_agents.domain.models.calendar import CalendarEntryStatus, PublishingPlatform
from enterprise_agents.domain.models.content import ContentFormat, ContentStatus, DifficultyLevel
from enterprise_agents.domain.models.engagement import CommentSentiment
from tests.factories import (
    make_calendar_entry,
    make_content_piece,
    make_draft_response,
    make_faq_pattern,
    make_topic,
    make_video_script,
    make_youtube_comment,
)


class TestFactories:
    def test_make_topic(self) -> None:
        topic = make_topic()
        assert topic.title != ""
        assert topic.category == "video_calling"
        assert topic.difficulty_level == DifficultyLevel.BEGINNER
        assert len(topic.keywords) == 1

    def test_make_topic_override(self) -> None:
        topic = make_topic(title="Custom Title", category="scam_prevention")
        assert topic.title == "Custom Title"
        assert topic.category == "scam_prevention"

    def test_make_video_script(self) -> None:
        script = make_video_script()
        assert script.title != ""
        assert len(script.chapters) == 2
        assert len(script.body_sections) == 1
        assert script.estimated_duration_minutes == 12

    def test_make_content_piece(self) -> None:
        piece = make_content_piece()
        assert piece.format == ContentFormat.BLOG_POST
        assert piece.status == ContentStatus.DRAFT

    def test_make_content_piece_custom_format(self) -> None:
        piece = make_content_piece(fmt=ContentFormat.EMAIL_NEWSLETTER)
        assert piece.format == ContentFormat.EMAIL_NEWSLETTER

    def test_make_calendar_entry(self) -> None:
        entry = make_calendar_entry()
        assert entry.platform == PublishingPlatform.YOUTUBE
        assert entry.status == CalendarEntryStatus.PLANNED

    def test_make_youtube_comment(self) -> None:
        comment = make_youtube_comment()
        assert comment.sentiment == CommentSentiment.QUESTION
        assert comment.author == "SeniorTechLearner"

    def test_make_faq_pattern(self) -> None:
        faq = make_faq_pattern()
        assert faq.frequency == 12
        assert faq.could_be_video_topic is True

    def test_make_draft_response(self) -> None:
        draft = make_draft_response()
        assert draft.tone == "warm_and_patient"
        assert draft.approved is False
