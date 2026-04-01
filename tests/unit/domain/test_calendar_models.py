"""Tests for calendar domain models — written FIRST per TDD cycle."""

from datetime import UTC, datetime

from enterprise_agents.domain.models.calendar import (
    CalendarEntry,
    CalendarEntryStatus,
    PublishingPlatform,
    PublishingSchedule,
)


class TestPublishingPlatform:
    def test_all_platforms_exist(self) -> None:
        expected = {"youtube", "email", "blog", "twitter", "facebook"}
        assert {p.value for p in PublishingPlatform} == expected


class TestCalendarEntryStatus:
    def test_all_statuses_exist(self) -> None:
        expected = {"planned", "content_ready", "scheduled", "published", "skipped", "failed"}
        assert {s.value for s in CalendarEntryStatus} == expected


class TestCalendarEntry:
    def test_default_fields(self) -> None:
        entry = CalendarEntry(
            platform=PublishingPlatform.YOUTUBE,
            scheduled_at=datetime.now(tz=UTC),
        )
        assert entry.status == CalendarEntryStatus.PLANNED
        assert entry.priority == 5
        assert entry.tags == []
        assert entry.topic_id is None
        assert entry.content_piece_id is None

    def test_with_all_fields(self) -> None:
        from uuid import uuid4

        tid = uuid4()
        cpid = uuid4()
        entry = CalendarEntry(
            topic_id=tid,
            content_piece_id=cpid,
            platform=PublishingPlatform.EMAIL,
            scheduled_at=datetime(2026, 4, 1, 10, 0, tzinfo=UTC),
            status=CalendarEntryStatus.CONTENT_READY,
            priority=1,
            tags=["scam_alert", "urgent"],
            notes="Time-sensitive content",
        )
        assert entry.topic_id == tid
        assert entry.priority == 1
        assert len(entry.tags) == 2


class TestPublishingSchedule:
    def test_defaults(self) -> None:
        schedule = PublishingSchedule()
        assert schedule.youtube_days == [1, 4]  # Mon, Thu
        assert schedule.email_days == [3]  # Wed
        assert schedule.timezone == "America/New_York"

    def test_custom_schedule(self) -> None:
        schedule = PublishingSchedule(
            youtube_days=[0, 2, 4],
            email_days=[1, 4],
            timezone="America/Chicago",
        )
        assert len(schedule.youtube_days) == 3
        assert schedule.timezone == "America/Chicago"
