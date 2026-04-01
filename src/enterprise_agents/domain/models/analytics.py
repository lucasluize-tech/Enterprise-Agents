"""Analytics domain models: PerformanceMetric, AudienceGrowthSnapshot, RevenueMetric."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from pydantic import BaseModel, Field

from enterprise_agents.domain.models.calendar import PublishingPlatform


class PerformanceMetric(BaseModel):
    content_piece_id: UUID
    platform: PublishingPlatform
    views: int = 0
    likes: int = 0
    comments_count: int = 0
    shares: int = 0
    watch_time_minutes: float = 0.0
    click_through_rate: float = 0.0
    subscriber_gain: int = 0
    measured_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))


class AudienceGrowthSnapshot(BaseModel):
    platform: PublishingPlatform
    total_subscribers: int
    new_subscribers_period: int
    period_start: datetime
    period_end: datetime
    measured_at: datetime = Field(default_factory=lambda: datetime.now(tz=UTC))


class RevenueMetric(BaseModel):
    platform: PublishingPlatform
    ad_revenue: float = 0.0
    sponsorship_revenue: float = 0.0
    affiliate_revenue: float = 0.0
    period_start: datetime
    period_end: datetime
    currency: str = "USD"
