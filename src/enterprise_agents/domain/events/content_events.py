"""Content-related domain events."""

from __future__ import annotations

from enterprise_agents.domain.events.base import DomainEvent


class TopicResearched(DomainEvent):
    event_type: str = "topic.researched"


class ScriptGenerated(DomainEvent):
    event_type: str = "script.generated"


class ContentRepurposed(DomainEvent):
    event_type: str = "content.repurposed"


class ContentScheduled(DomainEvent):
    event_type: str = "content.scheduled"


class ContentPublished(DomainEvent):
    event_type: str = "content.published"


class PublishFailed(DomainEvent):
    event_type: str = "content.publish_failed"
