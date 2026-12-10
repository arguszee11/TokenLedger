from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

import pytest

from tokenledger.models import LogRecord


def make_record() -> LogRecord:
    return LogRecord(
        timestamp=datetime(2026, 12, 1, 10, 15, 2, tzinfo=timezone.utc),
        provider="openai",
        model="gpt-4o",
        feature="chatbot",
        input_tokens=1200,
        output_tokens=350,
        latency_ms=1840,
        status="ok",
    )


def test_fields_are_readable() -> None:
    r = make_record()
    assert r.model == "gpt-4o"
    assert r.feature == "chatbot"
    assert r.input_tokens == 1200
    assert r.timestamp.day == 1


def test_total_tokens() -> None:
    assert make_record().total_tokens() == 1550


def test_equal_when_same_values() -> None:
    assert make_record() == make_record()


def test_cannot_change_after_creation() -> None:
    r = make_record()
    with pytest.raises(FrozenInstanceError):
        r.model = "other"  # type: ignore[misc]