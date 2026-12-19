"""TfL, ARSO/DHMZ weather, Elia load, MIMIT fuel and DWD pollen catalog pins."""

import sys
from pathlib import Path

import pytest

from atlas.formatters import LAYER_BLURB, headline
from atlas.stations import LAYER_META, STATION_CATALOG

_NEW_LAYERS = ("line_status", "grid_load", "pollen_danger")


def _gaia(module: str):
    root = Path(__file__).resolve().parents[2]
    for path in (root / "gaia", root / "oracles" / "core"):
        if path.is_dir() and str(path) not in sys.path:
            sys.path.insert(0, str(path))
    return pytest.importorskip(module)


def test_open_eu_points_are_catalogued():
    expected = {
        "tfl-status-": ("line_status", "gaia.line.status.read@v1", 20),
        "si-wx-": ("weather", "gaia.weather.read@v1", 12),
        "hr-wx-": ("weather", "gaia.weather.read@v1", 12),
        "elia-load-": ("grid_load", "gaia.grid.load.read@v1", 1),
        "it-fuel-": ("fuel_price", "gaia.fuel.price.read@v1", 12),
        "dwd-pollen-": ("pollen_danger", "gaia.pollen.danger.read@v1", 27),
    }
    for prefix, (layer, capability, count) in expected.items():
        rows = {device_id: meta for device_id, meta in STATION_CATALOG.items() if device_id.startswith(prefix)}
        assert len(rows) == count, prefix
        for meta in rows.values():
            assert (meta["layer"], meta["capability"], meta["kind"], meta["mode"]) == (
                layer, capability, "point", "live")
            assert -90 <= meta["lat"] <= 90 and -180 <= meta["lon"] <= 180
    for layer in _NEW_LAYERS:
        assert set(LAYER_META[layer]["labels"]) == {"en", "ru", "es", "fr", "zh"}
        assert layer in LAYER_BLURB
    assert sum(count for _, _, count in expected.values()) == 84


def test_catalogue_coordinates_match_gaia_tables():
    pack = _gaia("gaia.devices.live_open_eu")
    for line_id, (lat, lon, _) in pack.TFL_LINES.items():
        meta = STATION_CATALOG[f"tfl-status-{line_id}"]
        assert (meta["lat"], meta["lon"]) == (lat, lon)
    for device_id, _, lat, lon, _ in pack.ARSO_WEATHER_MESH + pack.DHMZ_WEATHER_MESH:
        meta = STATION_CATALOG[device_id]
        assert (meta["lat"], meta["lon"]) == (lat, lon)
    assert (STATION_CATALOG["elia-load-01"]["lat"], STATION_CATALOG["elia-load-01"]["lon"]) == (
        pack.ELIA_LOAD_PIN[1], pack.ELIA_LOAD_PIN[2])
    for city, (lat, lon, _) in pack.MIMIT_FUEL_CITIES.items():
        meta = STATION_CATALOG[f"it-fuel-{city}"]
        assert (meta["lat"], meta["lon"]) == (lat, lon)
    for key, (lat, lon, *_) in pack.DWD_POLLEN_REGIONS.items():
        meta = STATION_CATALOG[f"dwd-pollen-{key}"]
        assert (meta["lat"], meta["lon"]) == (lat, lon)


def test_headlines_keep_honesty_labels():
    assert headline("line_status", {"line_disrupted": 0, "line_status_severity": 10}) == "Good Service"
    assert headline("grid_load", {"demand_mw": 10314}) == "Load 10314 MW"
    assert headline("pollen_danger", {"pollen_danger_index": 2}) == "Danger 2/3"
    assert headline("fuel_price", {"diesel_eur_l": 2.14, "petrol_benzina_eur_l": 1.879}) == (
        "Diesel 2.14 €/L · Benzina 1.879 €/L")
    assert "CO₂" in LAYER_BLURB["grid_load"] or "CO2" in LAYER_BLURB["grid_load"]
    assert "grain" in LAYER_BLURB["pollen_danger"]
    assert "weather" in LAYER_BLURB["line_status"]
