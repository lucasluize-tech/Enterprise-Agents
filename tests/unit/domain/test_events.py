"""Tests for domain events — written FIRST per TDD cycle."""

from datetime import datetime
from uuid import UUID

import pytest
from pydantic import ValidationError

from enterprise_agents.domain.events.base import DomainEvent
from enterprise_agents.domain.events.content_events import (
    ContentPublished,
    ContentRepurposed,
    ContentScheduled,
    PublishFailed,
    ScriptGenerated,
    TopicResearched,
)
from enterprise_agents.domain.events.engagement_events import (
    CommentReceived,
    ResponseDrafted,
)


class TestDomainEvent:
    def test_creation(self) -> None:
        event = DomainEvent(
            event_type="test.event",
            payload={"key": "value"},
        )
        assert isinstance(event.event_id, UUID)
        assert event.event_type == "test.event"
        assert isinstance(event.timestamp, datetime)
        assert event.correlation_id == ""
        assert event.source_agent == ""
        assert event.payload == {"key": "value"}

    def test_immutable(self) -> None:
        event = DomainEvent(event_type="test", payload={})
        with pytest.raises(ValidationError):
            event.event_type = "changed"  # type: ignore[misc]

    def test_with_correlation(self) -> None:
        event = DomainEvent(
            event_type="test",
            correlation_id="pipeline-123",
            source_agent="research",
            payload={"data": "test"},
        )
        assert event.correlation_id == "pipeline-123"
        assert event.source_agent == "research"

    def test_serialization_roundtrip(self) -> None:
        event = DomainEvent(
            event_type="test.roundtrip",
            payload={"nested": {"key": "value"}},
        )
        json_str = event.model_dump_json()
        restored = DomainEvent.model_validate_json(json_str)
        assert restored.event_id == event.event_id
        assert restored.event_type == event.event_type
        assert restored.payload == event.payload


class TestContentEvents:
    def test_topic_researched(self) -> None:
        event = TopicResearched(
            payload={
                "topic_id": "abc",
                "title": "Video Calling Guide",
                "category": "video_calling",
            },
            source_agent="content_research",
        )
        assert event.event_type == "topic.researched"

    def test_script_generated(self) -> None:
        event = ScriptGenerated(
            payload={"script_id": "s1", "topic_id": "t1", "estimated_duration": 10},
            source_agent="script_generation",
        )
        assert event.event_type == "script.generated"

    def test_content_repurposed(self) -> None:
        event = ContentRepurposed(
            payload={"content_piece_id": "cp1", "format": "blog_post"},
        )
        assert event.event_type == "content.repurposed"

    def test_content_scheduled(self) -> None:
        event = ContentScheduled(
            payload={"calendar_entry_id": "ce1", "platform": "youtube"},
        )
        assert event.event_type == "content.scheduled"

    def test_content_published(self) -> None:
        event = ContentPublished(
            payload={"content_piece_id": "cp1", "published_url": "https://youtube.com/v/123"},
        )
        assert event.event_type == "content.published"

    def test_publish_failed(self) -> None:
        event = PublishFailed(
            payload={"content_piece_id": "cp1", "error_message": "API timeout", "retry_count": 2},
        )
        assert event.event_type == "content.publish_failed"


class TestEngagementEvents:
    def test_comment_received(self) -> None:
        event = CommentReceived(
            payload={"comment_id": "c1", "video_id": "v1", "text": "How do I zoom?"},
        )
        assert event.event_type == "engagement.comment_received"

    def test_response_drafted(self) -> None:
        event = ResponseDrafted(
            payload={"draft_id": "d1", "comment_id": "c1"},
        )
        assert event.event_type == "engagement.response_drafted"


class TestEventInheritance:
    def test_all_events_are_domain_events(self) -> None:
        events = [
            TopicResearched(payload={}),
            ScriptGenerated(payload={}),
            ContentRepurposed(payload={}),
            ContentScheduled(payload={}),
            ContentPublished(payload={}),
            PublishFailed(payload={}),
            CommentReceived(payload={}),
            ResponseDrafted(payload={}),
        ]
        for event in events:
            assert isinstance(event, DomainEvent)

    def test_events_have_unique_ids(self) -> None:
        e1 = TopicResearched(payload={})
        e2 = TopicResearched(payload={})
        assert e1.event_id != e2.event_id
