"""Analytics provider port interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from enterprise_agents.domain.models.analytics import AudienceGrowthSnapshot, PerformanceMetric


class IAnalyticsProvider(ABC):
    """Port for fetching analytics data from external platforms."""

    @abstractmethod
    async def get_video_performance(self, video_id: str) -> PerformanceMetric | None: ...

    @abstractmethod
    async def get_audience_growth(
        self, platform: str, days: int = 30
    ) -> AudienceGrowthSnapshot | None: ...
