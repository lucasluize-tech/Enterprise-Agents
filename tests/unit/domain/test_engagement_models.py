"""Tests for engagement domain models — written FIRST per TDD cycle."""

from datetime import UTC, datetime
from uuid import uuid4

from enterprise_agents.domain.models.engagement import (
    CommentSentiment,
    DraftResponse,
    FAQPattern,
    YouTubeComment,
)


class TestCommentSentiment:
    def test_all_sentiments_exist(self) -> None:
        expected = {"positive", "negative", "neutral", "question", "confused"}
        assert {s.value for s in CommentSentiment} == expected


class TestYouTubeComment:
    def test_creation(self) -> None:
        comment = YouTubeComment(
            external_id="abc123",
            video_id="vid456",
            author="GrandmaJane",
            text="How do I make the text bigger?",
            published_at=datetime.now(tz=UTC),
        )
        assert comment.sentiment is None
        assert comment.is_reply is False
        assert comment.parent_comment_id is None

    def test_with_sentiment(self) -> None:
        comment = YouTubeComment(
            external_id="abc123",
            video_id="vid456",
            author="GrandmaJane",
            text="This was so helpful!",
            sentiment=CommentSentiment.POSITIVE,
            published_at=datetime.now(tz=UTC),
        )
        assert comment.sentiment == CommentSentiment.POSITIVE

    def test_reply(self) -> None:
        comment = YouTubeComment(
            external_id="reply789",
            video_id="vid456",
            author="Helper",
            text="Go to Settings > Display",
            is_reply=True,
            parent_comment_id="abc123",
            published_at=datetime.now(tz=UTC),
        )
        assert comment.is_reply is True
        assert comment.parent_comment_id == "abc123"


class TestFAQPattern:
    def test_creation(self) -> None:
        faq = FAQPattern(question_pattern="How do I increase font size?")
        assert faq.frequency == 1
        assert faq.representative_comments == []
        assert faq.suggested_response is None
        assert faq.could_be_video_topic is False

    def test_updated_faq(self) -> None:
        faq = FAQPattern(
            question_pattern="How do I video call?",
            frequency=15,
            representative_comments=["How do I FaceTime?", "Zoom help?"],
            suggested_response="Here's our tutorial: ...",
            could_be_video_topic=True,
        )
        assert faq.frequency == 15
        assert faq.could_be_video_topic is True


class TestDraftResponse:
    def test_creation(self) -> None:
        draft = DraftResponse(
            comment_id=uuid4(),
            response_text="Great question! Here's how...",
        )
        assert draft.tone == "warm_and_patient"
        assert draft.approved is False

    def test_approved_draft(self) -> None:
        draft = DraftResponse(
            comment_id=uuid4(),
            response_text="Thank you for watching!",
            approved=True,
        )
        assert draft.approved is True
