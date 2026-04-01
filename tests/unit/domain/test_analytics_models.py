"""Tests for analytics domain models — written FIRST per TDD cycle."""

from datetime import UTC, datetime
from uuid import uuid4

from enterprise_agents.domain.models.analytics import (
    AudienceGrowthSnapshot,
    PerformanceMetric,
    RevenueMetric,
)
from enterprise_agents.domain.models.calendar import PublishingPlatform


class TestPerformanceMetric:
    def test_default_zeros(self) -> None:
        metric = PerformanceMetric(
            content_piece_id=uuid4(),
            platform=PublishingPlatform.YOUTUBE,
        )
        assert metric.views == 0
        assert metric.likes == 0
        assert metric.comments_count == 0
        assert metric.shares == 0
        assert metric.watch_time_minutes == 0.0
        assert metric.click_through_rate == 0.0
        assert metric.subscriber_gain == 0

    def test_with_data(self) -> None:
        metric = PerformanceMetric(
            content_piece_id=uuid4(),
            platform=PublishingPlatform.YOUTUBE,
            views=15000,
            likes=1200,
            comments_count=85,
            watch_time_minutes=4500.5,
            click_through_rate=0.08,
            subscriber_gain=150,
        )
        assert metric.views == 15000
        assert metric.click_through_rate == 0.08


class TestAudienceGrowthSnapshot:
    def test_creation(self) -> None:
        now = datetime.now(tz=UTC)
        snapshot = AudienceGrowthSnapshot(
            platform=PublishingPlatform.YOUTUBE,
            total_subscribers=5000,
            new_subscribers_period=250,
            period_start=now,
            period_end=now,
        )
        assert snapshot.total_subscribers == 5000
        assert snapshot.new_subscribers_period == 250


class TestRevenueMetric:
    def test_default_zeros(self) -> None:
        now = datetime.now(tz=UTC)
        rev = RevenueMetric(
            platform=PublishingPlatform.YOUTUBE,
            period_start=now,
            period_end=now,
        )
        assert rev.ad_revenue == 0.0
        assert rev.sponsorship_revenue == 0.0
        assert rev.affiliate_revenue == 0.0
        assert rev.currency == "USD"

    def test_with_revenue(self) -> None:
        now = datetime.now(tz=UTC)
        rev = RevenueMetric(
            platform=PublishingPlatform.YOUTUBE,
            ad_revenue=1250.50,
            sponsorship_revenue=500.00,
            affiliate_revenue=320.75,
            period_start=now,
            period_end=now,
        )
        total = rev.ad_revenue + rev.sponsorship_revenue + rev.affiliate_revenue
        assert total == pytest.approx(2071.25)


# Need pytest for approx
import pytest  # noqa: E402
