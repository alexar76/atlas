"""ATLAS handoff tests with a real directory lock and in-process requests."""

import asyncio

import httpx
import pytest

from atlas import main
from atlas.aggregator import Aggregator


@pytest.mark.asyncio
async def test_ready_requires_a_fresh_completed_poll(monkeypatch):
    state = {"status": "starting", "ok": True, "stale": False, "poll_count": 0, "stations": 0}
    monkeypatch.setattr(main.aggregator, "health", lambda: state)
    transport = httpx.ASGITransport(app=main.app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        assert (await client.get("/ready")).status_code == 503
        state.update(status="ok", poll_count=1, stations=5)
        assert (await client.get("/ready")).status_code == 200
        state["stale"] = True
        assert (await client.get("/ready")).status_code == 503


@pytest.mark.asyncio
async def test_volume_activation_allows_map_but_gates_stateful_requests(tmp_path, monkeypatch):
    old = main.VolumeOwner(tmp_path)
    new = main.VolumeOwner(tmp_path)
    assert old.acquire() and not new.acquire()
    monkeypatch.setattr(main.app.state, "volume_owner", new, raising=False)
    monkeypatch.setattr(main.aggregator, "snapshot", lambda: {"stations": [], "status": "ok"})
    activated = []

    async def activate(owner):
        activated.append(owner)
        owner.active.set()

    monkeypatch.setattr(main, "_start_writers", activate)
    task = asyncio.create_task(main._activate(new))
    monkeypatch.setattr(main.app.state, "activation", task, raising=False)
    transport = httpx.ASGITransport(app=main.app)
    try:
        async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.get("/api/v1/snapshot")
            assert response.headers["x-atlas-standby"] == new.marker
            assert response.json()["status"] == "ok"
            post = asyncio.create_task(client.post("/api/v1/snapshot"))
            await asyncio.sleep(0.08)
            assert not post.done() and not activated
            old.close()
            await asyncio.wait_for(task, 1)
            assert (await post).status_code == 405
            assert activated == [new]
            assert "x-atlas-standby" not in (await client.get("/api/v1/snapshot")).headers
    finally:
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
        old.close()
        new.close()


@pytest.mark.asyncio
async def test_standby_does_not_run_full_warm_or_change_active_settings(settings):
    agg = Aggregator(settings)
    settings.gaia_requests_per_minute = 72
    agg.set_standby(True)
    assert agg._gaia.settings.gaia_requests_per_minute == 36
    assert settings.gaia_requests_per_minute == 72
    agg._kick_warm(["gnss-ga-01"])
    assert agg._warm_task is None
    agg.set_standby(False)
    assert agg._gaia.settings is settings
