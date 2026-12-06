"""The radar archive records observed stations and leaves gaps on upstream misses."""

from unittest.mock import AsyncMock

import pytest

from atlas.aggregator import Aggregator
from atlas.status_archive import StatusArchive
from atlas.status_sampler import StatusSampler


RADAR_RELAY = "nexrad-status-01"
SOURCE = "https://api.weather.gov/radar/stations"


@pytest.fixture
def radar_aggregator(settings):
    aggregator = Aggregator(settings)
    relay = {
        "id": RADAR_RELAY, "layer": "radar", "source": SOURCE,
        "mode": "live", "live": True, "online": True,
    }
    aggregator._snapshot["stations"] = [relay]
    aggregator._fleet_by_id[RADAR_RELAY] = relay
    return aggregator


@pytest.mark.asyncio
async def test_missing_radar_cluster_does_not_archive_relay_placeholder(radar_aggregator, tmp_path):
    radar_aggregator._invoke = AsyncMock(return_value=None)
    archive = StatusArchive(tmp_path / "status.sqlite3")
    sampler = StatusSampler(fetch=radar_aggregator.ensure_layer_readings, archive=archive)

    assert await sampler.tick() == 0
    assert not archive.path.exists()


@pytest.mark.asyncio
async def test_last_known_radar_stays_visible_but_is_not_archived_again(radar_aggregator, tmp_path):
    numbers = {"latitude": 35.33, "longitude": -97.28, "radar_latency_s": 45.0}
    radar_aggregator._invoke = AsyncMock(side_effect=[
        {"reading": {"values": numbers, "hotspots": [{
            **numbers, "radar_id": "KTLX", "status": "Down", "operability": "RDA - Off-line",
        }]}},
        None,
        {"reading": {"values": numbers}},
    ])

    async def fetch(layers):
        return await radar_aggregator.ensure_layer_readings(layers, force=True)

    archive = StatusArchive(tmp_path / "status.sqlite3")
    sampler = StatusSampler(fetch=fetch, archive=archive)

    assert await sampler.tick() == 1
    assert await sampler.tick() == 0
    assert await sampler.tick() == 0
    [visible] = radar_aggregator.product_stations()
    assert visible["radar_id"] == "KTLX"
    assert visible["stale"] is True
    [saved] = archive.window(layer="radar")["samples"]
    assert saved["station_id"] == "KTLX"
    assert saved["status"] == "Down"
