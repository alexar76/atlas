"""Commercial invariants for the USGS station registry/history store."""

from __future__ import annotations

from atlas.fleet import expand_map_objects
from atlas.water_quality_history import WaterQualityHistoryStore


def _row(*, value: float = 7.2, observed_at: str = "2026-08-27T12:00:00Z"):
    return {
        "station_id": "12345678",
        "name": "Example River",
        "latitude": 38.9,
        "longitude": -77.1,
        "ph": value,
        "observed_at": observed_at,
        "available_parameters": ["ph"],
        "approval_status": "Provisional",
        "qualifiers": ["Ice"],
        "observation_metadata": {
            "ph": {
                "parameter_code": "00400",
                "observed_at": observed_at,
                "approval_status": "Provisional",
                "qualifier": "Ice",
            },
        },
    }


def test_history_is_bounded_deduplicated_persistent_and_uptime_is_poll_based(tmp_path):
    path = tmp_path / "water-quality.json"
    store = WaterQualityHistoryStore(str(path), history_limit=4)
    bbox = (-78.0, 38.0, -76.0, 40.0)

    store.observe(bbox, [_row()], polled_at="2026-08-27T12:00:01Z")
    store.observe(bbox, [_row()], polled_at="2026-08-27T12:05:01Z")
    summary = store.summary("12345678")
    assert summary["observation_uptime_pct"] == 100.0
    assert summary["uptime_checks"] == 2
    assert summary["history_count"] == 1  # redraw/poll did not invent a sample

    store.observe(bbox, [], polled_at="2026-08-27T12:10:01Z")
    assert store.summary("12345678")["observation_uptime_pct"] == 66.67

    store.observe(
        bbox,
        [_row(value=7.3, observed_at="2026-08-27T12:15:00Z")],
        polled_at="2026-08-27T12:15:01Z",
    )
    detail = WaterQualityHistoryStore(str(path), history_limit=4).detail("12345678")
    assert detail["uptime_checks"] == 4
    assert detail["uptime_successful_checks"] == 3
    assert detail["observation_uptime_pct"] == 75.0
    assert [sample["values"]["ph"] for sample in detail["history"]] == [7.2, 7.3]
    assert "fresh ATLAS polls" in detail["uptime_basis"]


def test_water_quality_map_has_one_nonempty_point_per_station():
    parent = {
        "id": "usgs-wq-01",
        "layer": "water_quality",
        "kind": "event",
        "online": True,
        "live": True,
        "source": "https://api.waterdata.usgs.gov",
        "hotspots": [
            _row(),
            _row(value=7.3),  # repeated series/page cannot create a second point
            {
                "station_id": "87654321",
                "latitude": 38.8,
                "longitude": -77.0,
                # registry coordinate but no contracted measurement
            },
        ],
    }

    points = expand_map_objects([parent])
    assert len(points) == 1
    assert points[0]["id"] == "usgs-wq-site-12345678"
    assert (points[0]["lat"], points[0]["lon"]) == (38.9, -77.1)
    assert points[0]["approval_status"] == "Provisional"
    assert points[0]["observation_metadata"]["ph"]["qualifier"] == "Ice"


def test_handoff_does_not_decode_unchanged_history(tmp_path, monkeypatch):
    import json

    path = tmp_path / "history.json"
    path.write_text('{"stations":{"123":{"checks":1}}}', encoding="utf-8")
    store = WaterQualityHistoryStore(str(path))
    original = store._data

    def unexpected(*args, **kwargs):
        raise AssertionError("unchanged history was decoded twice")

    monkeypatch.setattr(json, "loads", unexpected)
    store.refresh_after_handoff()
    assert store._data is original


def test_handoff_recognizes_same_size_replacement_during_load(tmp_path, monkeypatch):
    import json
    import os

    path = tmp_path / "history.json"
    path.write_text('{"stations":{"123":{"checks":1}}}', encoding="utf-8")
    new = tmp_path / "new.json"
    new.write_text('{"stations":{"123":{"checks":2}}}', encoding="utf-8")
    stamp = path.stat().st_mtime_ns
    os.utime(new, ns=(stamp, stamp))
    decode = json.load

    def replace_before_decode(source):
        new.replace(path)
        return decode(source)

    with monkeypatch.context() as patch:
        patch.setattr(json, "load", replace_before_decode)
        store = WaterQualityHistoryStore(str(path))
    assert store._data["stations"]["123"]["checks"] == 1
    store.refresh_after_handoff()
    assert store._data["stations"]["123"]["checks"] == 2


def test_lazy_history_survives_reload_and_concurrent_first_access(tmp_path, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor

    path = tmp_path / "history.json"
    path.write_text('{"stations":{"123":{"checks":1}}}', encoding="utf-8")
    store = WaterQualityHistoryStore(str(path), lazy=True)
    calls = []
    load = store._load

    def counted_load():
        calls.append(True)
        load()

    monkeypatch.setattr(store, "_load", counted_load)
    store.refresh_after_handoff()
    assert calls == []
    path.write_text('{"stations":{"123":{"checks":2}}}', encoding="utf-8")
    with ThreadPoolExecutor(max_workers=4) as readers:
        results = list(readers.map(store.summary, ["123"] * 8))
    assert len(calls) == 1
    assert all(row["uptime_checks"] == 2 for row in results)

    path.write_text('{"stations":{"123":{"checks":3}}}', encoding="utf-8")
    store.refresh_after_handoff()
    assert store.summary("123")["uptime_checks"] == 3
