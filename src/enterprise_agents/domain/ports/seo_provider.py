"""SEO provider port interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from enterprise_agents.domain.models.content import SEOKeyword


class ISEOProvider(ABC):
    """Port for SEO keyword research and trend data."""

    @abstractmethod
    async def get_trending_keywords(
        self,
        niche: str,
        category: str,
        limit: int = 20,
    ) -> list[SEOKeyword]: ...

    @abstractmethod
    async def get_search_volume(self, keyword: str) -> int | None: ...

    @abstractmethod
    async def get_keyword_difficulty(self, keyword: str) -> float | None: ...
