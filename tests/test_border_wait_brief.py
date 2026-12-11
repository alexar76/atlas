"""``atlas.border.wait.brief@v1`` — CBP/CBSA desk, tabular verdict, fail-closed."""

from __future__ import annotations

import time
from typing import Any

import jsonschema
import pytest

from atlas.products import CAP_BY_ID, border_wait_brief, invoke_product


def _pin(
    device_id: str,
    *,
    lat: float,
    lon: float,
    passenger: float | None = 10.0,
    commercial: float | None = 20.0,
    port_open: float = 1.0,
    lanes: dict[str, float] | None = None,
    age_s: float = 120.0,
    live: bool = True,
) -> dict[str, Any]:
    values: dict[str, Any] = {
        "port_open": port_open,
        "source_published_unix": time.time() - age_s,
        "latitude": lat,
        "longitude": lon,
    }
    if passenger is not None:
        values["passenger_delay_min"] = passenger
    if commercial is not None:
        values["commercial_delay_min"] = commercial
    if lanes:
        values.update(lanes)
    direction = "us_bound" if device_id.startswith("cbp-wait-") else "canada_bound"
    label = f"{'CBP' if direction == 'us_bound' else 'CBSA'} · {device_id}"
    return {
        "id": device_id,
        "layer": "border_wait",
        "live": live,
        "mode": "live",
        "has_reading": True,
        "lat": lat,
        "lon": lon,
        "label": label,
        "place": "test crossing",
        "values": values,
        "source": f"https://example.test/{device_id}",
    }


PEACE_CBP = _pin(
    "cbp-wait-090101",
    lat=42.91,
    lon=-78.91,
    passenger=12.0,
    commercial=25.0,
    lanes={"passenger_lanes_open": 4.0, "commercial_lanes_open": 2.0},
)
PEACE_CBSA = _pin(
    "cbsa-wait-peace-bridge",
    lat=42.91,
    lon=-78.91,
    passenger=8.0,
    commercial=18.0,
)
AMBASSADOR_CBP = _pin(
    "cbp-wait-380001",
    lat=42.31,
    lon=-83.07,
    passenger=55.0,
    commercial=70.0,
    lanes={"passenger_lanes_open": 3.0},
)


class TestBorderWaitBrief:
    def test_crossing_id_returns_verdict_and_lanes_for_cbp(self):
        out = border_wait_brief({"crossing_id": "cbp-wait-090101"}, [PEACE_CBP, AMBASSADOR_CBP])
        assert out["ok"] is True
        assert out["capability_id"] == "atlas.border.wait.brief@v1"
        assert out["sku"] == "atlas.border.wait.brief@v1"
        assert out["crossing_id"] == "cbp-wait-090101"
        assert out["direction"] == "us_bound"
        assert out["passenger_min"] == 12.0
        assert out["commercial_min"] == 25.0
        assert out["lanes"]["passenger_lanes_open"] == 4.0
        assert out["verdict"] == "go_now"
        assert isinstance(out["age_sec"], float)
        assert out["receipt"]["capability_id"] == "atlas.border.wait.brief@v1"
        assert "U.S.-bound" in " ".join(out["limitations"])

    def test_cbsa_has_no_lanes_and_canada_bound_honesty(self):
        out = border_wait_brief({"crossing_id": "cbsa-wait-peace-bridge"}, [PEACE_CBSA, PEACE_CBP])
        assert out["ok"] is True
        assert out["direction"] == "canada_bound"
        assert out["lanes"] is None
        assert out["verdict"] == "go_now"
        assert any("Canada-bound" in line for line in out["limitations"])

    def test_nearest_lat_lon_prefers_direction_filter(self):
        out = border_wait_brief(
            {"lat": 42.91, "lon": -78.91, "direction": "canada"},
            [PEACE_CBP, PEACE_CBSA, AMBASSADOR_CBP],
        )
        assert out["ok"] is True
        assert out["crossing_id"] == "cbsa-wait-peace-bridge"
        assert out["direction"] == "canada_bound"

    def test_alts_are_same_direction_only(self):
        out = border_wait_brief(
            {"crossing_id": "cbp-wait-090101", "max_alt_km": 400},
            [PEACE_CBP, PEACE_CBSA, AMBASSADOR_CBP],
        )
        assert out["ok"] is True
        alt_ids = [row["crossing_id"] for row in out["alts"]]
        assert "cbp-wait-380001" in alt_ids
        assert "cbsa-wait-peace-bridge" not in alt_ids
        assert out["alts"][0]["verdict"] == "try_alt"

    def test_commercial_sort_and_verdict_use_truck_waits(self):
        def near(label, passenger, commercial, port_open=1):
            return _pin(f"cbp-wait-{label}", lat=42.9, lon=-78.9, passenger=passenger,
                        commercial=commercial, port_open=port_open)

        stations = [PEACE_CBP, near("slow", 1, 60), near("fast", 40, 0),
                    near("unknown", 2, None), near("closed", 3, 0, port_open=0)]
        query = {"crossing_id": PEACE_CBP["id"]}
        default = border_wait_brief(query, stations)
        assert default["alts"][0]["crossing_id"] == "cbp-wait-slow"
        assert default["verdict"] == "go_now"

        truck = invoke_product("atlas.border.wait.brief@v1", {**query, "sort_by": "commercial_min"}, stations)
        assert truck["query"]["sort_by"] == "commercial_min"
        assert truck["verdict"] == "consider_wait"
        assert [(a["crossing_id"], a["verdict"]) for a in truck["alts"]] == [
            ("cbp-wait-fast", "go_now"), ("cbp-wait-slow", "try_alt"),
            ("cbp-wait-unknown", "unknown"), ("cbp-wait-closed", "try_alt"),
        ]

    def test_invalid_sort_refused_by_schema_and_product(self):
        data = {"crossing_id": PEACE_CBP["id"], "sort_by": "bad"}
        schema = CAP_BY_ID["atlas.border.wait.brief@v1"]["input_schema"]
        with pytest.raises(jsonschema.ValidationError):
            jsonschema.validate(data, schema)
        assert not border_wait_brief(data, [PEACE_CBP])["ok"]

    def test_closed_port_is_try_alt_not_go_now(self):
        closed = _pin("cbp-wait-071201", lat=45.01, lon=-73.45, passenger=5.0, port_open=0.0)
        out = border_wait_brief({"crossing_id": "cbp-wait-071201"}, [closed])
        assert out["ok"] is True
        assert out["verdict"] == "try_alt"

    def test_missing_waits_yield_unknown_not_green(self):
        bare = _pin(
            "cbp-wait-250401",
            lat=32.55,
            lon=-117.03,
            passenger=None,
            commercial=None,
        )
        out = border_wait_brief({"crossing_id": "cbp-wait-250401"}, [bare])
        assert out["ok"] is True
        assert out["passenger_min"] is None
        assert out["commercial_min"] is None
        assert out["verdict"] == "unknown"

    def test_refuse_when_no_live_pins(self):
        sim = {**PEACE_CBP, "live": False}
        out = border_wait_brief({"crossing_id": "cbp-wait-090101"}, [sim])
        assert out["ok"] is False
        assert "LIVE" in out["refuse_reason"]

    def test_refuse_without_crossing_or_point(self):
        out = border_wait_brief({}, [PEACE_CBP])
        assert out["ok"] is False
        assert "crossing_id or lat/lon" in out["refuse_reason"]

    def test_invoke_dispatch_and_schema(self):
        out = invoke_product(
            "atlas.border.wait.brief@v1",
            {"crossing_id": "cbp-wait-090101"},
            [PEACE_CBP],
        )
        assert out["ok"] is True
        jsonschema.validate(out, CAP_BY_ID["atlas.border.wait.brief@v1"]["output_schema"])

    @pytest.mark.parametrize(
        "passenger,expected",
        [(0.0, "go_now"), (20.0, "go_now"), (21.0, "consider_wait"), (45.0, "consider_wait"), (46.0, "try_alt")],
    )
    def test_tabular_thresholds(self, passenger: float, expected: str):
        pin = _pin("cbp-wait-090101", lat=42.91, lon=-78.91, passenger=passenger)
        out = border_wait_brief({"crossing_id": "cbp-wait-090101"}, [pin])
        assert out["verdict"] == expected
