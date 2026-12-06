"""HTTP contract for searching recorded NEXRAD status."""

from datetime import datetime, timezone

import pytest
from fastapi.testclient import TestClient

from atlas import main, status_archive


PATH = "/api/v1/radar/status-history"
TIMELINE = "/api/v1/radar/status-timeline"
PARAMS = {
    "station_id": "KTLX",
    "start": "2026-11-01T10:00:00Z",
    "end": "2026-11-01T10:10:00Z",
}


@pytest.fixture
def history_client(monkeypatch, tmp_path):
    archive = status_archive.StatusArchive(tmp_path / "status-archive.jsonl")
    monkeypatch.setattr(status_archive, "ARCHIVE", archive)
    monkeypatch.setattr(main, "limiter", main.RateLimiter(100))
    return TestClient(main.app), archive


def test_history_filters_and_pages(history_client):
    client, archive = history_client
    rows = [
        {"radar_id": "KTLX", "status": "Up", "live": True},
        {"radar_id": "KFDR", "status": "Down", "live": True},
    ]
    for hour, minute, second in [(9, 59, 59), (10, 0, 0), (10, 10, 0), (10, 20, 0)]:
        archive.append(
            "radar", rows, ts=datetime(2026, 11, 1, hour, minute, second, tzinfo=timezone.utc),
        )

    params = {**PARAMS, "start": "2026-11-01T14:59:59.5+05:00", "limit": 1}
    first = client.get(PATH, params=params)
    assert first.status_code == 200, first.text
    page = first.json()
    assert page["sample_count"] == 1
    assert page["samples"][0]["station_id"] == "KTLX"
    assert page["samples"][0]["ts"] == PARAMS["start"]
    assert page["next_cursor"]

    params["cursor"] = page["next_cursor"]
    second = client.get(PATH, params=params)
    assert second.status_code == 200, second.text
    assert second.json()["sample_count"] == 1
    assert second.json()["samples"][0]["ts"] == PARAMS["end"]
    assert second.json()["next_cursor"] is None
    assert client.get(PATH, params={**params, "station_id": "KFDR"}).status_code == 422


@pytest.mark.parametrize("overrides", [
    {"station_id": "bad station"},
    {"start": "2026-11-01"},
    {"start": "2026-11-01T10:00:00"},
    {"start": "2026-02-29T10:00:00Z"},
    {"start": "2026-11-01T10:00:00+00:60"},
    {"start": "2026-11-01T05:30:00-05:00"},
    {"cursor": "not-a-cursor"},
    {"limit": 0},
    {"limit": 1001},
])
def test_history_rejects_bad_query(history_client, overrides):
    client, _ = history_client
    assert client.get(PATH, params={**PARAMS, **overrides}).status_code == 422


def test_history_uses_api_rate_limit(history_client, monkeypatch):
    client, _ = history_client
    monkeypatch.setattr(main, "limiter", main.RateLimiter(1))
    first = client.get(PATH, params=PARAMS)
    assert first.status_code == 200, first.text
    assert first.json()["samples"] == []
    assert first.json()["next_cursor"] is None
    assert client.get(PATH, params=PARAMS).status_code == 429


def test_timeline_reports_an_observed_outage_separately_from_a_gap(history_client, monkeypatch):
    client, archive = history_client
    monkeypatch.setenv("ATLAS_STATUS_ARCHIVE_INTERVAL_S", "600")
    archive.append(
        "radar", [{"radar_id": "KTLX", "status": "Down", "operability": "RDA - Off-line", "live": True}],
        ts=datetime(2026, 11, 1, 10, 0, tzinfo=timezone.utc),
    )
    response = client.get(TIMELINE, params={**PARAMS, "end": "2026-11-01T10:20:00Z"})
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["gap_after_s"] == 900
    assert [segment["state"] for segment in body["segments"]] == ["degraded", "gap"]
    assert body["totals_ms"]["degraded"] == 900_000
    assert body["totals_ms"]["gap"] == 300_000


@pytest.mark.parametrize("end", ["2026-11-01T10:00:00Z", "2026-11-01T09:00:00Z", "2029-01-01T00:00:00Z"])
def test_timeline_rejects_empty_reversed_and_oversized_windows(history_client, end):
    client, _ = history_client
    assert client.get(TIMELINE, params={**PARAMS, "end": end}).status_code == 422
