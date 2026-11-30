"""``atlas.fire.incident.near@v1`` — NIFC incidents near a point, not FIRMS."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

import jsonschema
import pytest

from atlas.fleet import expand_map_objects
from atlas.products import CAP_BY_ID, fire_incident_near, invoke_product

UTC = timezone.utc
_ACRE_TO_HA = 0.40468564224


def _parent(rows: list[dict[str, Any]], *, live: bool = True) -> dict[str, Any]:
    end = (datetime.now(UTC) + timedelta(hours=1)).isoformat()
    for row in rows:
        row.setdefault("valid_until", end)
        row.setdefault("claim_class", "nifc_current_incident")
    return {
        "id": "nifc-wfigs-01",
        "layer": "wildfire_incidents",
        "live": live,
        "mode": "live",
        "online": True,
        "has_reading": True,
        "lat": 39.8,
        "lon": -98.5,
        "source": "https://services3.arcgis.com/T4QMspbfLg3qTGWY/nifc-wfigs",
        "values": {"wildfire_incident_count": float(len(rows))},
        "hotspots": rows,
        "hotspot_count": len(rows),
    }


def _pins(rows: list[dict[str, Any]], *, live: bool = True) -> list[dict[str, Any]]:
    return expand_map_objects([_parent(rows, live=live)], expand=True)


CLOSE = {
    "event_id": "2026-CA-00001",
    "title": "Creek Fire",
    "area_ha": round(500 * _ACRE_TO_HA, 3),
    "percent_contained": 15.0,
    "latitude": 37.80,
    "longitude": -119.50,
    "state": "CA",
}
NEAR = {
    "event_id": "2026-CA-00002",
    "title": "Ridge Fire",
    "area_ha": round(120 * _ACRE_TO_HA, 3),
    "percent_contained": 40.0,
    "latitude": 38.10,
    "longitude": -120.10,
    "state": "CA",
}
FAR = {
    "event_id": "2026-OR-00009",
    "title": "Far Fire",
    "area_ha": 10.0,
    "percent_contained": 90.0,
    "latitude": 45.0,
    "longitude": -122.0,
    "state": "OR",
}


class TestFireIncidentNear:
    def test_incidents_within_radius_with_acres_and_risk_band(self):
        out = fire_incident_near(
            {"lat": 37.77, "lon": -119.55, "radius_km": 80},
            _pins([CLOSE, NEAR, FAR]),
        )
        assert out["ok"] is True
        assert out["capability_id"] == "atlas.fire.incident.near@v1"
        assert out["sku"] == "atlas.fire.incident.near@v1"
        assert out["risk_band"] == "active_close"
        assert out["incident_count"] == 2
        names = {row["name"] for row in out["incidents"]}
        assert names == {"Creek Fire", "Ridge Fire"}
        creek = next(row for row in out["incidents"] if row["name"] == "Creek Fire")
        assert creek["acres"] == pytest.approx(500.0, rel=1e-3)
        assert creek["percent_contained"] == 15.0
        assert creek["distance_km"] < 25.0
        assert out["receipt"]["capability_id"] == "atlas.fire.incident.near@v1"
        assert any("not FIRMS" in line for line in out["limitations"])

    def test_empty_radius_with_live_feed_is_none_not_refuse(self):
        out = fire_incident_near(
            {"lat": 37.77, "lon": -119.55, "radius_km": 10},
            _pins([FAR]),
        )
        assert out["ok"] is True
        assert out["risk_band"] == "none"
        assert out["incidents"] == []

    def test_nearby_band_when_closest_beyond_active_close(self):
        out = fire_incident_near(
            {"lat": 37.77, "lon": -119.55, "radius_km": 80},
            _pins([NEAR]),
        )
        assert out["ok"] is True
        assert out["risk_band"] == "nearby"
        assert out["incidents"][0]["distance_km"] > 25.0

    def test_refuse_when_nifc_offline(self):
        out = fire_incident_near(
            {"lat": 37.77, "lon": -119.55, "radius_km": 50},
            _pins([CLOSE], live=False),
        )
        assert out["ok"] is False
        assert "offline" in out["refuse_reason"].lower() or "stale" in out["refuse_reason"].lower()

    def test_registered_parent_needs_a_reading_to_report_zero_incidents(self):
        parent = _parent([])
        query = {"lat": 37.77, "lon": -119.55}
        assert fire_incident_near(query, [parent])["risk_band"] == "none"
        parent.update(online=False, has_reading=False, values={})
        assert fire_incident_near(query, [parent])["ok"] is False

    def test_refuse_when_layer_absent(self):
        out = fire_incident_near({"lat": 37.77, "lon": -119.55}, [])
        assert out["ok"] is False
        assert out["capability_id"] == "atlas.fire.incident.near@v1"

    def test_colocated_counts_stay_separate(self):
        firms = {
            "id": "firms-pt-1",
            "layer": "fire",
            "live": True,
            "lat": 37.78,
            "lon": -119.56,
            "values": {"brightness_k": 320.0},
            "has_reading": True,
        }
        out = fire_incident_near(
            {"lat": 37.77, "lon": -119.55, "radius_km": 50, "include_colocated": True},
            [*_pins([CLOSE]), firms],
        )
        assert out["ok"] is True
        assert out["colocated_counts"]["firms"] == 1
        assert "FIRMS" in out["colocated_counts"]["note"]

    def test_invoke_dispatch_and_schema(self):
        out = invoke_product(
            "atlas.fire.incident.near@v1",
            {"lat": 37.77, "lon": -119.55, "radius_km": 50},
            _pins([CLOSE]),
        )
        assert out["ok"] is True
        jsonschema.validate(out, CAP_BY_ID["atlas.fire.incident.near@v1"]["output_schema"])
