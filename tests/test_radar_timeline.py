"""Timeline accounting for fresh NEXRAD observations and gaps in their archive."""

import json
from datetime import datetime, timedelta, timezone

import pytest

from atlas.radar_timeline import build_timeline
from atlas.status_archive import StatusArchive


START = datetime(2026, 12, 1, 10, tzinfo=timezone.utc)
STATION = "KTLX"


def at(minute):
    return START + timedelta(minutes=minute)


def label(minute):
    return at(minute).isoformat().replace("+00:00", "Z")


def row(minute, **overrides):
    return {
        "station_id": STATION, "layer": "radar", "ts": label(minute),
        "status": "Operate", "operability": "RDA - On-line", "live": True,
        **overrides,
    }


def archive_with(tmp_path, rows):
    path = tmp_path / "legacy.jsonl"
    path.write_text("".join(json.dumps(sample) + "\n" for sample in rows), encoding="utf-8")
    return StatusArchive(tmp_path / "status.sqlite3", legacy_path=path)


def test_predecessor_carries_into_window_only_for_remaining_grace(tmp_path):
    archive = archive_with(tmp_path, [
        row(-10), row(7, station_id="KBMX"), row(8, operability="RDA - Off-line"), row(30),
    ])
    timeline = build_timeline(archive, STATION, start=START, end=at(30))

    assert timeline["mode"] == "segments"
    assert timeline["buckets"] == []
    assert timeline["sample_count"] == 1
    assert timeline["segments"] == [
        {"start": label(0), "end": label(5), "state": "operational",
         "status": "Operate", "operability": "RDA - On-line"},
        {"start": label(5), "end": label(8), "state": "gap", "status": None, "operability": None},
        {"start": label(8), "end": label(23), "state": "degraded",
         "status": "Operate", "operability": "RDA - Off-line"},
        {"start": label(23), "end": label(30), "state": "gap", "status": None, "operability": None},
    ]
    assert timeline["totals_ms"] == {"operational": 300_000, "degraded": 900_000, "unknown": 0, "gap": 600_000}


def test_an_expired_predecessor_and_observation_at_end_do_not_fill_a_gap(tmp_path):
    archive = archive_with(tmp_path, [row(-15), row(20)])
    timeline = build_timeline(archive, STATION, start=START, end=at(20))

    assert timeline["sample_count"] == 0
    assert timeline["segments"] == [
        {"start": label(0), "end": label(20), "state": "gap", "status": None, "operability": None},
    ]
    assert timeline["totals_ms"] == {"operational": 0, "degraded": 0, "unknown": 0, "gap": 1_200_000}


def test_unknown_stale_and_nonlive_samples_are_not_operational(tmp_path):
    archive = archive_with(tmp_path, [
        row(0, status="Unknown"), row(10, stale=True), row(20, live=False), row(30),
    ])
    timeline = build_timeline(archive, STATION, start=START, end=at(40))

    assert timeline["sample_count"] == 4
    assert [(s["start"], s["end"], s["state"], s["status"]) for s in timeline["segments"]] == [
        (label(0), label(10), "unknown", "Unknown"),
        (label(10), label(30), "unknown", "Operate"),
        (label(30), label(40), "operational", "Operate"),
    ]
    assert timeline["totals_ms"] == {"operational": 600_000, "degraded": 0, "unknown": 1_800_000, "gap": 0}


def test_newest_record_at_a_shared_timestamp_defines_state(tmp_path):
    archive = archive_with(tmp_path, [row(0, status="Down"), row(0)])
    timeline = build_timeline(archive, STATION, start=START, end=at(10))

    assert timeline["sample_count"] == 2
    assert len(timeline["segments"]) == 1
    assert timeline["segments"][0]["state"] == "operational"


def test_fragmented_window_uses_bounded_buckets_with_exact_state_durations(tmp_path):
    archive = archive_with(tmp_path, [row(i, status="Down" if i % 2 else "Operate") for i in range(481)])
    exact = build_timeline(archive, STATION, start=START, end=at(480))
    assert exact["mode"] == "segments"
    assert len(exact["segments"]) == 480

    timeline = build_timeline(archive, STATION, start=START, end=at(481))
    assert timeline["mode"] == "buckets"
    assert timeline["segments"] == []
    assert timeline["sample_count"] == 481
    assert timeline["totals_ms"] == {"operational": 241 * 60_000, "degraded": 240 * 60_000, "unknown": 0, "gap": 0}
    buckets = timeline["buckets"]
    assert len(buckets) == 240
    assert buckets[0]["start"] == timeline["start"] and buckets[-1]["end"] == timeline["end"]
    assert all(a["end"] == b["start"] for a, b in zip(buckets, buckets[1:]))
    assert all(sum(bucket["durations_ms"].values()) == 120_250 for bucket in buckets)
    for state, duration in timeline["totals_ms"].items():
        assert sum(bucket["durations_ms"][state] for bucket in buckets) == duration


def test_supports_full_retention_window_and_rejects_longer_windows(tmp_path):
    archive = archive_with(tmp_path, [])
    end = START + timedelta(days=730)
    result = build_timeline(archive, STATION, start=START, end=end)
    assert result["totals_ms"]["gap"] == 730 * 86_400_000
    with pytest.raises(ValueError):
        build_timeline(archive, STATION, start=START, end=end + timedelta(microseconds=1))
