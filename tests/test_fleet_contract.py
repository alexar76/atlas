"""Only ask GAIA for devices that its current gateway actually registers."""

import asyncio
import json
import time

import httpx
import pytest
import pytest_asyncio

from atlas import aggregator, fleet
from atlas.layer_counts import build_layer_counts


def inventory(*ids):
    return {"count": len(ids), "devices": [{"device_id": did, "source": "test"} for did in ids]}


@pytest_asyncio.fixture
async def gateway(settings, monkeypatch):
    # Include two devices sharing one capability and a virtual pin that must
    # keep its own query while routing to a different GAIA device.
    catalog = {did: fleet.STATION_CATALOG[did] for did in (
        "fintraffic-road-01", "trafikverket-road-01", "s2-tempelhof",
        "imerg-01", "soil-berlin", "lst-berlin", "gfm-flood-01",
        "frost-blindern-01", "om-wx-01", "usgs-wq-01", "firms-fire-01",
        "cz-aq-prague-libus-01", "safecast-paris",
        "aurn-01", "sta-01", "snow-teton", "ea-tide-e70039", "hubeau-paris-01",
        "vic-meuse-01", "feeder-adsb-01", "usdm-01",
    )}
    for module in (aggregator, fleet):
        monkeypatch.setattr(module, "STATION_CATALOG", catalog)
    settings.gaia_requests_per_minute = 1_000_000_000
    settings.warm_all_on_fleet = True
    agg = aggregator.Aggregator(settings)
    status = inventory("fintraffic-road-01", "s2-l2a-01", "om-wx-01")
    calls = []
    failing = set()

    def upstream(request):
        payload = json.loads(request.content)
        if payload["capability_id"] == "gaia.fleet.status@v1":
            output = status
        else:
            data = payload["input"]
            calls.append((payload["capability_id"], data))
            if data["device_id"] in failing:
                return httpx.Response(200, json={"ok": False, "error": "DeviceOffline"})
            output = {"reading": {"values": {"temperature_c": 7.5}}}
            if data["device_id"].startswith("ea-tide-"):
                output["reading"]["values"] = {"water_level_maod": 0.4, "observation_unix": time.time() - 60}
            if payload["capability_id"] == "gaia.road.read@v1":
                output["reading"]["hotspots"] = [{
                    "station_id": data["device_id"], "latitude": 61, "longitude": 24, "temperature_c": 7.5,
                }]
        return httpx.Response(200, json={"ok": True, "output": output})

    agg._client = httpx.AsyncClient(base_url=settings.gaia_url, transport=httpx.MockTransport(upstream))
    try:
        yield agg, status, calls, failing
    finally:
        await agg.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize(("device", "reason"), [
    ("vic-meuse-01", "no_warning"), ("vic-meuse-01", "no_coverage"),
    ("vic-meuse-01", "stale_bulletin"), ("feeder-adsb-01", "no_fresh_ingest"),
    ("vic-meuse-01", "bulletin_refresh"),
    ("usdm-01", "catalog_warming"),
    ("cz-aq-prague-libus-01", "no_pm25"),
    ("cz-aq-prague-libus-01", "stale_pm25"),
    ("cz-aq-prague-libus-01", "air_refresh"),
    ("safecast-paris", "no_cpm"),
    ("safecast-paris", "cpm_refresh"),
    ("aurn-01", "source_unavailable"), ("sta-01", "source_unavailable"),
    ("ea-tide-e70039", "source_unavailable"), ("hubeau-paris-01", "source_unavailable"),
])
async def test_registered_source_pause_withdraws_cached_pin_and_resumes(gateway, device, reason):
    agg, status, calls, _ = gateway
    agg.settings.warm_all_on_fleet = False
    status.update(inventory(device))
    await agg.refresh_fleet()
    assert (await agg.station_detail(device, fresh=True))["has_reading"]
    calls.clear()
    status["devices"][0]["read_pause"] = {"reason": reason, "until": time.time() + 60}
    snap = await agg.refresh_fleet()
    pin = next(s for s in snap["stations"] if s["id"] == device)
    assert pin["registered"] and not pin["online"] and not pin["has_reading"]
    assert pin["read_pause"]["reason"] == reason
    detail = await agg.station_detail(device, fresh=True)
    assert detail["registered"] and not detail["refreshing"]
    assert "not registered" not in detail["status_line"]
    assert not calls and device not in agg._readings
    status.update(inventory(device))
    await agg.refresh_fleet()
    assert (await agg.station_detail(device))["has_reading"]
    assert calls


@pytest.mark.asyncio
@pytest.mark.parametrize("reason,seconds", [
    ("no_warning", -1), ("no_warning", 999999),
    ("untrusted", 30), ("no_fresh_ingest", 30),
])
async def test_invalid_or_expired_pause_does_not_hide_warning(gateway, reason, seconds):
    agg, status, calls, _ = gateway
    status.update(inventory("vic-meuse-01"))
    status["devices"][0]["read_pause"] = {"reason": reason, "until": time.time() + seconds}
    await agg.refresh_fleet()
    assert (await agg.station_detail("vic-meuse-01", fresh=True))["has_reading"]
    assert calls


def test_non_finite_pause_is_ignored():
    for until in (float("nan"), float("inf"), True, "soon"):
        row = {"read_pause": {"reason": "no_warning", "until": until}}
        assert fleet.read_pause("vic-meuse-01", row) is None


@pytest.mark.asyncio
async def test_pause_expires_even_when_next_poll_does_not_arrive(gateway, monkeypatch):
    agg, status, calls, _ = gateway
    agg.settings.warm_all_on_fleet = False
    did = "vic-meuse-01"
    status.update(inventory(did))
    now = time.time()
    status["devices"][0]["read_pause"] = {"reason": "no_warning", "until": now + 30}
    await agg.refresh_fleet()
    assert not calls
    monkeypatch.setattr(time, "time", lambda: now + 31)
    pin = next(s for s in agg.snapshot()["stations"] if s["id"] == did)
    assert "read_pause" not in pin and not pin["online"]
    assert (await agg.station_detail(did))["has_reading"]
    assert calls


@pytest.mark.asyncio
async def test_warm_batch_publishes_only_to_active_listeners(gateway, monkeypatch):
    from unittest.mock import AsyncMock

    agg, _, _, _ = gateway
    publish = AsyncMock()
    monkeypatch.setattr(agg, "_publish", publish)
    agg._kick_warm(["om-wx-01"])
    await agg._warm_task
    publish.assert_not_awaited()
    agg._readings.clear()
    q = agg.subscribe()
    try:
        agg._kick_warm(["om-wx-01"])
        await agg._warm_task
        publish.assert_awaited_once()
    finally:
        agg.unsubscribe(q)


@pytest.mark.asyncio
async def test_events_warming_viewport_and_detail_use_registered_devices(gateway):
    agg, status, calls, _ = gateway
    await agg.refresh_fleet()
    await agg._warm_task
    assert ("gaia.imagery.read@v1", {
        "device_id": "s2-l2a-01", **fleet.STATION_CATALOG["s2-tempelhof"]["query"],
    }) in calls
    assert ("gaia.road.read@v1", {"device_id": "fintraffic-road-01"}) in calls
    await agg.ensure_layer_readings({"road", "precipitation"}, force=True)
    view = await agg.refresh_viewport(west=-179, south=-80, east=179, north=80, force=True)
    detail = await agg.station_detail("imerg-01", fresh=True)
    assert {data["device_id"] for _, data in calls} == {d["device_id"] for d in status["devices"]}
    assert "trafikverket-road-01" not in view["requested"]
    assert not detail["online"] and not detail["registered"] and not detail["refreshing"]
    assert "not registered" in detail["status_line"]
    assert "imerg-01" not in agg._readings

    # The unregistered Oslo weather station must not consume the nearest slot.
    agg._readings.clear()
    calls.clear()
    await agg.ensure_nearest_readings(59.94, 10.72, {"weather"}, per_layer=1)
    assert [data["device_id"] for _, data in calls] == ["om-wx-01"]


@pytest.mark.asyncio
async def test_registered_device_failure_is_stale_but_removal_withdraws_reading(gateway):
    agg, status, calls, failing = gateway
    agg.settings.warm_all_on_fleet = False
    road = "trafikverket-road-01"
    status.update(inventory("fintraffic-road-01", road))
    await agg.refresh_fleet()
    assert ("gaia.road.read@v1", {"device_id": road}) in calls
    agg._readings[road]["fetched_at"] -= 120
    failing.add(road)
    detail = await agg.station_detail(road, fresh=True)
    assert detail["stale"] and detail["age_ms"] >= 120_000
    assert detail["values"] == {"temperature_c": 7.5}
    assert detail["cached"] and not detail["refreshing"]
    assert "stale" in detail["status_line"] and "online now" not in detail["status_line"]
    assert "Last known reading" in detail["summary"]

    status.update(inventory("fintraffic-road-01"))
    calls.clear()
    snap = await agg.refresh_fleet()
    pin = next(pin for pin in snap["stations"] if pin["id"] == road)
    assert not pin["online"] and not pin["registered"] and not pin["values"]
    assert not (await agg.station_detail(road, fresh=True))["has_reading"]
    assert not calls

    # Re-registration immediately restores polling, even inside the miss TTL.
    failing.clear()
    status.update(inventory("fintraffic-road-01", road))
    snap = await agg.refresh_fleet()
    assert ("gaia.road.read@v1", {"device_id": road}) in calls
    assert next(pin for pin in snap["stations"] if pin["id"] == road)["online"]


@pytest.mark.asyncio
async def test_device_removed_while_read_in_flight_cannot_repopulate_the_cache(gateway, monkeypatch):
    agg, status, _, _ = gateway
    agg.settings.warm_all_on_fleet = False
    device = "om-wx-01"
    await agg.refresh_fleet()
    entered, release = asyncio.Event(), asyncio.Event()
    invoke = agg._gaia.invoke

    async def delayed(capability_id, device_id=None, **kwargs):
        if device_id == device:
            entered.set()
            await release.wait()
        return await invoke(capability_id, device_id, **kwargs)

    monkeypatch.setattr(agg._gaia, "invoke", delayed)
    reading = asyncio.create_task(agg.station_detail(device, fresh=True))
    try:
        await asyncio.wait_for(entered.wait(), 1)
        status.update(inventory("fintraffic-road-01"))
        await agg.refresh_fleet()
    finally:
        release.set()
    detail = await reading
    assert not detail["online"] and "not registered" in detail["status_line"]
    assert agg._store.get_station(device) is None
    assert device not in {pin["id"] for pin in agg.snapshot()["stations"]}


@pytest.mark.asyncio
async def test_failed_road_read_is_stale_on_map_and_in_layer_counts(gateway):
    agg, status, _, failing = gateway
    agg.settings.warm_all_on_fleet = False
    road = "fintraffic-road-01"
    status.update(inventory(road))
    await agg.refresh_fleet()
    agg._readings[road]["fetched_at"] -= 120
    failing.add(road)
    await agg.station_detail(road, fresh=True)
    point = next(p for p in agg.product_stations() if p.get("parent_id") == road)
    assert point["stale"] and point["reading_age_ms"] >= 120_000
    detail = await agg.station_detail(point["id"])
    assert detail["cached"] and detail["age_ms"] >= 120_000
    assert "stale" in detail["status_line"] and "fresh reading" not in detail["status_line"]
    counts = agg.snapshot()["summary"]["layer_counts"]["road"]
    assert counts["count"] == 1 and counts["live_sources"] == 0 and counts["status"] == "stale"


def test_stale_station_is_still_counted_and_legacy_live_station_has_no_stale_flag():
    old = {"id": "wx-old", "online": True, "layer": "weather", "lat": 1, "lon": 2, "stale": True}
    live = {"id": "wx-live", "online": True, "layer": "weather", "lat": 2, "lon": 3}
    for rows, expected_live, status in (
        ([old], 0, "stale"), ([old, live], 1, "partial"), ([live], 1, "live"),
    ):
        counts = build_layer_counts(rows, ["weather"])["weather"]
        assert counts["count"] == len(rows) and counts["live_sources"] == expected_live
        assert counts["status"] == status


@pytest.mark.asyncio
async def test_registered_device_without_data_is_not_reported_as_still_warming(gateway):
    agg, status, calls, failing = gateway
    agg.settings.warm_all_on_fleet = False
    status.update(inventory("imerg-01", "soil-berlin", "lst-berlin", "frost-blindern-01"))
    failing.add("imerg-01")
    await agg.refresh_fleet()
    await agg.ensure_all_readings()
    assert {(cap, data["device_id"]) for cap, data in calls} == {
        ("gaia.precipitation.read@v1", "imerg-01"),
        ("gaia.soil_moisture.read@v1", "soil-berlin"),
        ("gaia.land_temperature.read@v1", "lst-berlin"),
        ("gaia.weather.read@v1", "frost-blindern-01"),
    }
    detail = await agg.station_detail("imerg-01")
    assert detail["registered"] and not detail["online"] and not detail["refreshing"]
    assert "read failed" in detail["status_line"]
    assert len(calls) == 4


@pytest.mark.asyncio
@pytest.mark.parametrize("broken", [
    {"count": 2, "devices": [{"device_id": "imerg-01"}]},
    inventory("imerg-01", "imerg-01"),
    inventory(123),
    {"devices": [{"device_id": "imerg-01"}]},
])
async def test_partial_status_does_not_replace_complete_inventory(gateway, broken):
    agg, status, _, _ = gateway
    agg.settings.warm_all_on_fleet = False
    await agg.refresh_fleet()
    previous = agg._fleet_by_id
    status.clear()
    status.update(broken)
    with pytest.raises(RuntimeError, match="keeping last confirmed inventory"):
        await agg.refresh_fleet()
    assert agg._fleet_by_id == previous


@pytest.mark.asyncio
async def test_empty_first_poll_does_not_probe_whole_catalog(gateway):
    agg, status, calls, _ = gateway
    status.update(inventory())
    with pytest.raises(RuntimeError):
        await agg.refresh_fleet()
    assert await agg.ensure_all_readings(force=True) == []
    assert not calls and agg._warm_task is None


def test_observation_pauses_are_source_specific():
    for device, reason in (("safecast-paris", "no_pm25"), ("cz-aq-prague-libus-01", "no_cpm")):
        hint = {"reason": reason, "until": time.time() + 60}
        assert fleet.read_pause(device, {"read_pause": hint}) is None


@pytest.mark.asyncio
@pytest.mark.parametrize("device", ["snow-teton", "ea-tide-e70039", "hubeau-paris-01"])
async def test_fixed_card_returns_while_one_read_is_queued(gateway, device, monkeypatch):
    agg, status, _, _ = gateway
    agg.settings.warm_all_on_fleet = False
    status.update(inventory(device))
    await agg.refresh_fleet()
    gate = asyncio.Event()
    queued = []

    async def delayed(key):
        queued.append(key)
        await gate.wait()
        return {"id": device, "has_reading": True, "values": {"latitude": 48., "observation_unix": time.time() - 60}}

    monkeypatch.setattr(agg, "_fetch_station_reading", delayed)
    try:
        first = await asyncio.wait_for(agg.station_detail(device), timeout=1.5)
        assert not first["has_reading"] and first["refreshing"]
        assert (await agg.station_detail(device))["refreshing"]
        assert len(agg._store._detached) == 1
    finally:
        gate.set()
        await asyncio.gather(*agg._store._detached)
    assert (await agg.station_detail(device))["has_reading"]
    assert queued == [device]


def test_source_hint_cannot_pause_groundwater_or_other_devices():
    for device in ("hubeau-groundwater-01", "om-wx-01", "sta-02"):
        hint = {"reason": "source_unavailable", "until": time.time() + 60}
        assert fleet.read_pause(device, {"read_pause": hint}) is None
