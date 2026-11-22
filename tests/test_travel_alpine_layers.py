"""Fuel prices, airport delays, border waits, avalanche danger; SLF snow and Danish grid points."""

import sys
import time
from pathlib import Path

import pytest

from atlas.formatters import FIELD_META, LAYER_BLURB, build_detail, headline, metric_rows
from atlas.map_objects import source_reading_expiry, without_expired_source_reading
from atlas.stations import LAYER_META, STATION_CATALOG

_NEW_LAYERS = ("fuel_price", "airport_status", "border_wait", "avalanche")


def _gaia(module: str):
    """GAIA's device tables: present in the monorepo, absent from the standalone ATLAS mirror."""
    root = Path(__file__).resolve().parents[2]
    for path in (root / "gaia", root / "oracles" / "core"):
        if path.is_dir() and str(path) not in sys.path:
            sys.path.insert(0, str(path))
    return pytest.importorskip(module)


def test_every_new_point_is_catalogued_under_its_layer_and_capability():
    expected = {
        "fr-fuel-": ("fuel_price", "gaia.fuel.price.read@v1", 12),
        "faa-status-": ("airport_status", "gaia.airport.status.read@v1", 30),
        "cbp-wait-": ("border_wait", "gaia.border.wait.read@v1", 14),
        "varsom-": ("avalanche", "gaia.avalanche.read@v1", 13),
        "slf-aval-": ("avalanche", "gaia.avalanche.read@v1", 12),
        "slf-snow-": ("snow", "gaia.snow.read@v1", 12),
        "dk-grid-": ("grid", "gaia.grid.read@v1", 2),
    }
    for prefix, (layer, capability, count) in expected.items():
        rows = {device_id: meta for device_id, meta in STATION_CATALOG.items() if device_id.startswith(prefix)}
        assert len(rows) == count, prefix
        for meta in rows.values():
            assert (meta["layer"], meta["capability"], meta["kind"], meta["mode"]) == (layer, capability, "point", "live")
            assert -90 <= meta["lat"] <= 90 and -180 <= meta["lon"] <= 180
    for layer in _NEW_LAYERS:
        assert set(LAYER_META[layer]["labels"]) == {"en", "ru", "es", "fr", "zh"}
        assert layer in LAYER_BLURB


def test_catalogue_coordinates_match_the_gaia_device_tables():
    alpine, travel = _gaia("gaia.devices.live_alpine"), _gaia("gaia.devices.live_travel")
    tables = (
        ("fr-fuel-{}", travel.FR_FUEL_CITIES), ("faa-status-{}", travel.FAA_AIRPORTS),
        ("cbp-wait-{}", travel.CBP_CROSSINGS), ("varsom-{}", alpine.VARSOM_REGIONS),
        ("slf-aval-{}", alpine.SLF_REGIONS), ("slf-snow-{}", alpine.SLF_IMIS_STATIONS),
    )
    for pattern, table in tables:
        for key, row in table.items():
            meta = STATION_CATALOG[pattern.format(key.lower())]
            assert (meta["lat"], meta["lon"]) == (row[0], row[1]), key
    for device_id, (_, lat, lon, _) in alpine.ENERGINET_AREAS.items():
        assert (STATION_CATALOG[device_id]["lat"], STATION_CATALOG[device_id]["lon"]) == (lat, lon)


def test_headlines_say_what_the_publisher_said():
    assert headline("fuel_price", {"diesel_eur_l": 2.19, "petrol_e10_eur_l": 1.99}) == "Diesel 2.19 €/L · E10 1.99 €/L"
    assert headline("fuel_price", {"petrol_sp98_eur_l": 2.0}) == "Fuel prices"
    assert headline("airport_status", {"ground_stop": 1, "delay_program_active": 1}) == "Ground stop"
    assert headline("airport_status", {"ground_stop": 0, "delay_program_active": 1,
                                       "departure_delay_max_min": 30}) == "Delays up to 30 min"
    assert headline("airport_status", {"ground_stop": 0, "delay_program_active": 0}) == "No FAA delay program"
    assert headline("border_wait", {"port_open": 1, "passenger_delay_min": 30}) == "Cars 30 min"
    assert headline("border_wait", {"port_open": 0}) == "Crossing closed"
    assert headline("avalanche", {"avalanche_danger_level": 3}) == "Danger level 3/5"
    assert headline("avalanche", {"avalanche_danger_level": 0}) == "No rating published"


def test_every_new_value_has_a_card_label():
    alpine, travel = _gaia("gaia.devices.live_alpine"), _gaia("gaia.devices.live_travel")
    shared = {"latitude", "longitude", "observation_unix", "source_published_unix", "source_expires_unix"}
    for device in (travel.FrFuelPrices, travel.FaaAirportStatus, travel.CbpBorderWait,
                   alpine.VarsomAvalanche, alpine.SlfAvalanche):
        assert set(device.fields) - shared <= set(FIELD_META), device.__name__


def test_readings_expire_on_the_publishers_clock():
    now = time.time()
    cases = {
        "faa-status-lga": ({"source_published_unix": now - 60}, now - 60 + 1800),
        "cbp-wait-250401": ({"source_published_unix": now - 60}, now - 60 + 2700),
        "varsom-3011": ({"source_published_unix": now - 60, "source_expires_unix": now + 500}, now + 500),
        "slf-aval-ch-5123": ({"source_published_unix": now - 60, "source_expires_unix": now + 900}, now + 900),
        "slf-snow-wfj2": ({"observation_unix": now - 600}, now - 600 + 10800),
        "dk-grid-dk1-01": ({"observation_unix": now - 300}, now - 300 + 2700),
    }
    for device_id, (values, expiry) in cases.items():
        station = {"id": device_id, "values": {"latitude": 1.0, **values}, "online": True}
        assert source_reading_expiry(station) == expiry, device_id
        assert without_expired_source_reading(station, now=now) is station
        expired = without_expired_source_reading(station, now=expiry + 1)
        assert expired["stale"] and expired["values"] == {}, device_id
    # A reading without its source time is never shown as current.
    assert without_expired_source_reading({"id": "faa-status-lga", "values": {"ground_stop": 1.0}}, now=now)["stale"]


def test_cards_on_shared_layers_name_their_own_source():
    now = time.time()
    snow = {"id": "slf-snow-wfj2", "layer": "snow", "values": {"snow_depth_cm": 37.5, "observation_unix": now - 600}}
    grid = {"id": "dk-grid-dk1-01", "layer": "grid",
            "values": {"carbon_intensity_gco2_kwh": 76.0, "observation_unix": now - 300}}
    assert "SLF IMIS" in build_detail(snow, cached=True, age_ms=500)["blurb"]
    assert "Energinet" in build_detail(grid, cached=True, age_ms=500)["blurb"]


def test_cards_show_pump_prices_to_the_tenth_of_a_cent_and_name_the_source_times():
    rows = {row["key"]: row for row in metric_rows(
        {"diesel_eur_l": 2.134, "source_published_unix": time.time() - 60, "source_expires_unix": time.time() + 60},
        layer="fuel_price",
    )}
    assert "2.134" in str(rows["diesel_eur_l"]["value"])
    assert rows["source_published_unix"]["label"] == "Published by the source"
    assert rows["source_expires_unix"]["label"] == "Valid until"
