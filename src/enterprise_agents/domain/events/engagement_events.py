"""Engagement-related domain events."""

from __future__ import annotations

from enterprise_agents.domain.events.base import DomainEvent


class CommentReceived(DomainEvent):
    event_type: str = "engagement.comment_received"


class ResponseDrafted(DomainEvent):
    event_type: str = "engagement.response_drafted"
