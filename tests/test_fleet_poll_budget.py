"""A slow GAIA relay must not delay later snapshots or reset the age of a reading."""

from __future__ import annotations

import asyncio
import json
from collections import Counter

import httpx
import pytest

from atlas import fleet
from atlas.aggregator import Aggregator
from atlas.readings import ReadingStore


@pytest.mark.asyncio
async def test_repeat_poll_publishes_fast_events_during_one_slow_retry(settings, monkeypatch):
    slow, fast = "jma-typhoon-01", "usgs-quake-01"
    monkeypatch.setattr(fleet, "wanted_station_ids", lambda devices: [slow, fast])
    settings.warm_all_on_fleet = False
    settings.fleet_poll_interval_s = 0.05
    settings.gaia_requests_per_minute = 1_000_000_000
    settings.gaia_max_retries = 1
    settings.gaia_retry_base_s = settings.gaia_retry_max_s = 0
    agg = Aggregator(settings)
    calls = Counter()
    release = asyncio.Event()

    async def upstream(request: httpx.Request) -> httpx.Response:
        device = json.loads(request.content)["input"].get("device_id")
        if device is None:
            output = {"devices": [{"device_id": did, "source": "test"} for did in (slow, fast)]}
        else:
            calls[device] += 1
            if device == slow and calls[device] in (2, 3):
                await release.wait()
                return httpx.Response(504)
            output = {"reading": {"values": {"magnitude": calls[device]}}}
        return httpx.Response(200, json={"ok": True, "output": output})

    def pins(snapshot):
        return {pin["id"]: pin for pin in snapshot["stations"]}

    agg._client = httpx.AsyncClient(base_url=settings.gaia_url, transport=httpx.MockTransport(upstream))
    try:
        await agg.refresh_fleet()
        for device in (slow, fast):
            agg._readings[device]["fetched_at"] -= 120
        # A late event must not keep the fleet lock or acquire a new slot on
        # each interval while the first request is still in progress.
        for _ in range(2):
            current = pins(await asyncio.wait_for(agg.refresh_fleet(), timeout=1))
            assert current[fast]["values"]["magnitude"] == 2
            assert current[slow]["values"]["magnitude"] == 1
            assert current[slow]["stale"] and current[slow]["reading_age_ms"] >= 120_000
            assert agg._store.in_flight == 1
            assert calls == {slow: 2, fast: 2}

        release.set()
        await asyncio.gather(*agg._store._detached)
        assert calls == {slow: 3, fast: 2}
        failed = pins(await agg.refresh_fleet())[slow]
        assert failed["stale"] and failed["reading_age_ms"] >= 120_000
        assert calls[slow] == 3  # failed attempt has its own cooldown
        await agg._ensure_readings([slow], force=True)
        recovered = pins(agg.snapshot())[slow]
        assert recovered["values"]["magnitude"] == 4 and not recovered.get("stale")
    finally:
        release.set()
        await asyncio.gather(*agg._store._detached, return_exceptions=True)
        await agg.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("raise_error", [True, False])
async def test_miss_does_not_make_an_old_reading_younger(settings, raise_error):
    store = ReadingStore(settings)
    device = "jma-typhoon-01"
    store.put(device, {"id": device, "values": {"intensity_kn": 55}})
    store.entries[device]["fetched_at"] -= 120
    rev = store.rev
    attempts = 0

    async def miss(device_id):
        nonlocal attempts
        attempts += 1
        if raise_error:
            raise RuntimeError("GAIA read failed")
        return {"id": device_id, "online": False, "values": {}}

    for _ in range(2):
        (station,) = await store.ensure([device], fetch=miss)
        assert station["stale"] and station["values"]["intensity_kn"] == 55
        assert store.age(device) >= 120
    assert attempts == 1 and store.rev == rev + 1


@pytest.mark.asyncio
@pytest.mark.parametrize("device", ["gnss-ga-01", "usdm-01"])
async def test_gaia_stale_cache_survives_map_expansion_and_detail(settings, device):
    agg = Aggregator(settings)
    point_id = "gnss-station:ga:TEST" if device == "gnss-ga-01" else "drought-st-CA"
    values = {"latitude": 36.0, "longitude": -120.0, "severity_score": 2.0}
    row = {**values, "station_id": "TEST", "state": "CA", "point_id": point_id}
    response = {"cache_stale": True, "cache_age_s": 3700.5}
    calls = []

    async def invoke(capability_id, device_id, *, extra_input=None):
        calls.append(device_id)
        return {"reading": {"values": values, "hotspots": [row], **response}}

    agg._invoke = invoke
    await agg._ensure_readings([device])
    await agg._ensure_readings([device])
    assert calls == [device]
    snapshot = agg.snapshot()
    parent = snapshot["stations"][0]
    assert parent["stale"] and parent["reading_age_ms"] >= 3_700_500
    counts = snapshot["summary"]["layer_counts"][parent["layer"]]
    assert counts["status"] == "stale" and counts["count"] == 1
    point = next(p for p in agg.product_stations() if p["id"] == point_id)
    assert point["stale"] and point["reading_age_ms"] >= 3_700_500
    for key in (device, point_id):
        detail = await agg.station_detail(key)
        assert detail["stale"] and detail["cached"] and detail["age_ms"] >= 3_700_500
        assert "stale" in detail["status_line"]
        assert "stale" in detail["headline"].lower()  # map popup uses only the headline
        assert "fresh reading" not in detail["status_line"]
        assert "online now" not in detail["status_line"]

    response.pop("cache_age_s")
    await agg._ensure_readings([device], force=True)
    assert agg._store.age(device) >= 3700.5
    response.update(cache_stale=False, cache_age_s=20)
    await agg._ensure_readings([device], force=True)
    fresh = agg.snapshot()["stations"][0]
    assert not fresh.get("stale") and 20_000 <= fresh["reading_age_ms"] < 30_000


@pytest.mark.asyncio
async def test_stale_cold_start_without_usable_age_is_not_labelled_fresh(settings):
    agg = Aggregator(settings)

    async def invoke(*args, **kwargs):
        return {"reading": {"cache_stale": True, "cache_age_s": float("nan"),
                            "values": {"drought_pct": 12}}}

    agg._invoke = invoke
    detail = await agg.station_detail("usdm-01")
    assert detail["stale"] and detail["age_ms"] == -1
    assert "stale" in detail["status_line"] and "fresh reading" not in detail["status_line"]
    assert agg.snapshot()["stations"][0]["reading_age_ms"] == -1


def test_cache_hints_are_scoped_to_the_two_relays():
    assert fleet.relay_cache_fields("gnss-euref-01", {"cache_stale": True, "cache_age_s": 20}) == {}
