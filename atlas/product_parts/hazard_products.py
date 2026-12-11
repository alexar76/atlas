"""Hazard and travel desk products: smoke, fire weather, situation brief, border wait, wildfire near."""

from __future__ import annotations

import math
import time
from typing import Any

from ..geo import utc_now
from ..stations import LAYER_META


# NOAA HMS analysis area: North America (Alaska and Canada to Mexico, Central America, Caribbean).
_HMS_SOUTH, _HMS_NORTH, _HMS_WEST, _HMS_EAST = 5.0, 84.0, -170.0, -50.0

# Border wait desk — tabular wait thresholds (minutes). Not a forecast.
_BORDER_GO_NOW_MAX = 20.0
_BORDER_CONSIDER_MAX = 45.0
_BORDER_DEFAULT_ALT_KM = 100.0
_BORDER_MAX_ALT_KM = 500.0
_ACRE_TO_HA = 0.40468564224
_FIRE_NEAR_DEFAULT_KM = 50.0
_FIRE_NEAR_MAX_KM = 250.0
_FIRE_ACTIVE_CLOSE_KM = 25.0


def smoke_operations(
    data: dict[str, Any],
    stations: list[dict[str, Any]],
    air_reading: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Exact asset containment in HMS polygons, fused with colocated PM/AQI."""
    try:
        lat, lon = float(data.get("lat")), float(data.get("lon"))
    except (TypeError, ValueError):
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": "lat and lon are required",
        }
    if not (math.isfinite(lat) and math.isfinite(lon) and -90 <= lat <= 90 and -180 <= lon <= 180):
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": "lat/lon outside WGS84 bounds",
            "query": {"lat": lat, "lon": lon},
        }
    if not (products._HMS_SOUTH <= lat <= products._HMS_NORTH and products._HMS_WEST <= lon <= products._HMS_EAST):
        # HMS analyses North America only. Elsewhere "inside none of the polygons" is not
        # evidence of clean air, so containment is refused instead of reported.
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": "outside the NOAA HMS analysis area (North America); smoke containment cannot be stated here",
            "query": {"lat": lat, "lon": lon},
        }
    asset_id = str(data.get("asset_id") or "").strip()[:160] or None
    query = {"lat": lat, "lon": lon, "asset_id": asset_id}

    polygons = [
        station for station in stations
        if isinstance(station, dict)
        and station.get("layer") == "smoke"
        and station.get("live")
        and isinstance(station.get("geometry"), dict)
    ]
    totals = {
        int(station["inventory_total"])
        for station in polygons
        if isinstance(station.get("inventory_total"), int)
    }
    unique_ids = {str(station.get("polygon_id") or station.get("id") or "") for station in polygons}
    complete = bool(polygons) and all(station.get("inventory_complete") is True for station in polygons)
    inventory_total = max(totals) if totals else 0
    if not complete or inventory_total < 1 or len(unique_ids) < inventory_total:
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": "complete LIVE HMS polygon inventory unavailable; containment would be unsafe",
            "query": query,
        }

    if any(not products.smoke_geometry_evaluable(station.get("geometry")) for station in polygons):
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": (
                "at least one HMS polygon geometry could not be evaluated; "
                "containment cannot be proven for the whole inventory"
            ),
            "query": query,
        }

    air = air_reading if isinstance(air_reading, dict) else {}
    air_values = air.get("values") if isinstance(air.get("values"), dict) else {}
    air_fields = ("pm2_5_ugm3", "us_aqi", "european_aqi", "air_quality_index")
    if not air.get("live") or not any(isinstance(air_values.get(key), (int, float)) for key in air_fields):
        return {
            "ok": False,
            "capability_id": "atlas.smoke.operations@v1",
            "refuse_reason": "colocated LIVE PM2.5/AQI evidence unavailable; smoke-only brief refused",
            "query": query,
        }

    matched = [station for station in polygons if products.point_in_smoke_geometry(lat, lon, station["geometry"])]
    matched.sort(key=lambda station: products._num_value(station, "severity_score"), reverse=True)
    smoke_evidence = []
    for station in matched:
        smoke_evidence.append({
            "polygon_id": station.get("polygon_id") or station.get("id"),
            "density": station.get("density"),
            "severity_score": products._num_value(station, "severity_score"),
            "satellite": station.get("satellite"),
            "start_time": station.get("start_time"),
            "end_time": station.get("end_time"),
            "centroid": {"lat": station.get("lat"), "lon": station.get("lon")},
            "bbox": station.get("bbox"),
            "vertex_count": station.get("vertex_count"),
            "geometry_digest": station.get("geometry_digest"),
            "geometry": station.get("geometry"),
            "source": station.get("source"),
            "gaia_attestation": (station.get("upstream_evidence") or {}).get("attestation"),
        })

    pm25 = float(air_values["pm2_5_ugm3"]) if isinstance(air_values.get("pm2_5_ugm3"), (int, float)) else None
    aqi_values = [
        float(air_values[key]) for key in ("us_aqi", "european_aqi", "air_quality_index")
        if isinstance(air_values.get(key), (int, float))
    ]
    max_aqi = max(aqi_values) if aqi_values else None
    inside = bool(matched)
    worst_density = str((matched[0] if matched else {}).get("density") or "none")
    if inside and (worst_density == "heavy" or (pm25 is not None and pm25 >= 35.5) or (max_aqi is not None and max_aqi >= 101)):
        status = "action"
    elif inside or (pm25 is not None and pm25 >= 35.5) or (max_aqi is not None and max_aqi >= 101):
        status = "elevated"
    elif (pm25 is not None and pm25 >= 12.0) or (max_aqi is not None and max_aqi >= 51):
        status = "watch"
    else:
        status = "routine"

    # HMS writes one dated product per UTC day, and the current day's does not exist
    # until the first daytime analysis — so the brief must name the analysis it read
    # rather than assert "current". Dates are per-polygon; disagreement means the
    # inventory spans two products and the newest is the honest label.
    product_dates = sorted({
        str(station.get("product_date")) for station in polygons
        if str(station.get("product_date") or "").strip()
    })
    analysis_date = product_dates[-1] if product_dates else None
    analysis_ages = [
        float(station["product_age_hours"]) for station in polygons
        if isinstance(station.get("product_age_hours"), (int, float))
    ]
    analysis_age_hours = round(min(analysis_ages), 2) if analysis_ages else None
    dated = f"{analysis_date} HMS" if analysis_date else "current HMS"

    drivers = [
        f"asset is inside {len(matched)} of {inventory_total} {dated} polygon(s)"
        if inside
        else f"asset is outside all {inventory_total} {dated} polygon(s)",
        f"PM2.5 at asset coordinate: {pm25:.1f} µg/m³" if pm25 is not None else "PM2.5 unavailable; AQI supplied",
    ]
    if max_aqi is not None:
        drivers.append(f"maximum supplied AQI: {max_aqi:.0f}")
    if analysis_date:
        age_note = (
            f" ({analysis_age_hours:.1f} h since that UTC day began)"
            if analysis_age_hours is not None else ""
        )
        drivers.append(f"HMS analysis product date: {analysis_date}{age_note}")
    if len(product_dates) > 1:
        drivers.append(
            "inventory spans more than one HMS product date: " + ", ".join(product_dates)
        )
    actions = ["Recheck on the next HMS analysis cycle and retain this signed receipt."]
    if inside:
        actions.insert(0, "Review outdoor work, filtration/HVAC posture, and worker exposure controls.")
    if status in {"action", "elevated"}:
        actions.append("Corroborate with the nearest regulatory ground monitor before health or evacuation decisions.")

    payload = {
        "ok": True,
        "capability_id": "atlas.smoke.operations@v1",
        "sku": "atlas.smoke.operations@v1",
        "generated_at": utc_now(),
        "query": query,
        "inside_smoke": inside,
        "operational_status": status,
        "summary": (
            f"{asset_id or 'Asset'} at {lat:.4f},{lon:.4f} is "
            + (
                f"inside {len(matched)} of {inventory_total} {dated} smoke polygon(s), "
                f"worst covering density {worst_density}"
                if inside
                else f"outside all {inventory_total} {dated} smoke polygon(s)"
            )
            + (
                f"; PM2.5 {pm25:.1f} µg/m³ at the same coordinate"
                if pm25 is not None
                else "; PM2.5 unavailable, AQI only"
            )
            + f"; operational status {status}."
        ),
        "drivers": drivers,
        "recommended_actions": actions,
        "smoke": smoke_evidence,
        "smoke_polygon_count": len(smoke_evidence),
        "hms_inventory_total": inventory_total,
        "hms_inventory_complete": True,
        "hms_analysis_date": analysis_date,
        "hms_analysis_age_hours": analysis_age_hours,
        "air_quality": {
            "kind": "modeled_coordinate",
            "lat": lat,
            "lon": lon,
            "values": {key: air_values.get(key) for key in air_fields if air_values.get(key) is not None},
            "units": air.get("units") or {},
            "observed_at": air.get("observed_at"),
            "source": air.get("source"),
            "attribution": air.get("attribution") or "Open-Meteo.com",
            "gaia_attestation": (air.get("upstream_evidence") or {}).get("attestation"),
        },
        "limitations": [
            "NOAA HMS density is qualitative and cloud/imagery limited; it is not measured PM2.5.",
            (
                f"Containment was decided against the {analysis_date} HMS analysis product, "
                "not a live satellite pass; HMS publishes one dated product per UTC day."
                if analysis_date else
                "The HMS product date was not supplied with this inventory."
            ),
            "Open-Meteo air quality is modeled grid data at the coordinate, not an on-site regulatory monitor.",
            "This evidence brief is for operational screening, not a medical, evacuation, or emergency order.",
        ],
        "attribution": [
            "NOAA/NESDIS Hazard Mapping System (HMS)",
            "Air-quality data by Open-Meteo.com (CC BY 4.0)",
        ],
    }
    payload["receipt"] = products.make_receipt(payload, capability_id="atlas.smoke.operations@v1")
    products.remember_receipt(payload["receipt"])
    payload["receipt_url"], payload["verifier_url"] = products._receipt_links(payload["receipt"])
    return payload


def fire_weather(data: dict[str, Any], stations: list[dict[str, Any]]) -> dict[str, Any]:
    """``atlas.fire.weather@v1`` — FIRMS and/or EFFIS + bounded nearby weather."""
    bbox = products._parse_bbox(data)
    if bbox is None:
        # Default: CONUS-ish window is too opinionated — require bbox for honesty.
        return {
            "ok": False,
            "capability_id": "atlas.fire.weather@v1",
            "refuse_reason": "west/south/east/north bbox required",
        }
    west, south, east, north = bbox
    try:
        limit = int(data.get("limit") or 24)
    except (TypeError, ValueError):
        limit = 24
    limit = max(1, min(limit, 80))
    include_air = bool(data.get("include_air"))
    raw_max_weather_km = data.get("max_weather_km")
    try:
        max_weather_km = float(250.0 if raw_max_weather_km is None else raw_max_weather_km)
    except (TypeError, ValueError):
        max_weather_km = 250.0
    max_weather_km = max(1.0, min(max_weather_km, 1000.0))
    raw_max_air_km = data.get("max_air_km")
    try:
        max_air_km = float(max_weather_km if raw_max_air_km is None else raw_max_air_km)
    except (TypeError, ValueError):
        max_air_km = max_weather_km
    max_air_km = max(1.0, min(max_air_km, 1000.0))

    live_fire = products._live_valued(products._stations_in_bbox(
        stations, west=west, south=south, east=east, north=north, layers={"fire"}
    ))
    live_effis = products._live_valued(products._stations_in_bbox(
        stations, west=west, south=south, east=east, north=north, layers={"effis"}
    ))
    if not live_fire and not live_effis:
        return {
            "ok": False,
            "capability_id": "atlas.fire.weather@v1",
            "refuse_reason": "no LIVE fire or EFFIS readings in bbox (sparse ≠ covered)",
            "bbox": {"west": west, "south": south, "east": east, "north": north},
            "attribution": (
                "NASA FIRMS and/or Copernicus EFFIS — cite the source that is present"
            ),
        }

    live_fire.sort(key=lambda s: products._num_value(s, "brightness_k"), reverse=True)
    live_effis.sort(
        key=lambda s: (products._num_value(s, "area_ha"), products._num_value(s, "severity_score")),
        reverse=True,
    )
    hotspots = [products._citation(s) for s in live_fire[:limit]]
    effis_fires = [products._citation(s) for s in live_effis[:limit]]
    anchor = live_fire[0] if live_fire else live_effis[0]
    try:
        alat, alon = float(anchor["lat"]), float(anchor["lon"])
    except (TypeError, ValueError, KeyError):
        return {
            "ok": False,
            "capability_id": "atlas.fire.weather@v1",
            "refuse_reason": "fire pin missing coordinates",
        }

    weather_candidates = [
        s
        for s in stations
        if isinstance(s, dict)
        and s.get("layer") == "weather"
        and s.get("live")
        and (s.get("values") or s.get("has_reading"))
    ]
    nearest_wx: dict[str, Any] | None = None
    nearest_km: float | None = None
    for s in weather_candidates:
        try:
            lat, lon = float(s["lat"]), float(s["lon"])
        except (TypeError, ValueError, KeyError):
            continue
        d = products._haversine_km(alat, alon, lat, lon)
        if nearest_km is None or d < nearest_km:
            nearest_km = d
            nearest_wx = s

    nearest_wx_candidate = nearest_wx
    nearest_wx_candidate_km = nearest_km
    if nearest_km is None or nearest_km > max_weather_km:
        nearest_wx = None

    nearest_air: dict[str, Any] | None = None
    air_km: float | None = None
    if include_air:
        for s in stations:
            if not isinstance(s, dict) or s.get("layer") != "air":
                continue
            if not (s.get("live") and (s.get("values") or s.get("has_reading"))):
                continue
            try:
                lat, lon = float(s["lat"]), float(s["lon"])
            except (TypeError, ValueError, KeyError):
                continue
            d = products._haversine_km(alat, alon, lat, lon)
            if air_km is None or d < air_km:
                air_km = d
                nearest_air = s
    nearest_air_candidate = nearest_air
    nearest_air_candidate_km = air_km
    if air_km is None or air_km > max_air_km:
        nearest_air = None

    wx_vals = (nearest_wx or {}).get("values") if nearest_wx else {}
    wx_vals = wx_vals if isinstance(wx_vals, dict) else {}
    wind = wx_vals.get("wind_mps")
    humidity = wx_vals.get("humidity_pct")
    temp = wx_vals.get("temperature_c")

    drivers: list[str] = []
    if live_fire:
        drivers.append(
            f"{len(hotspots)} LIVE FIRMS hotspot(s) in bbox (of {len(live_fire)} total)"
        )
    if live_effis:
        drivers.append(
            f"{len(effis_fires)} LIVE EFFIS fire(s) in bbox (of {len(live_effis)} total)"
        )
    if nearest_wx and nearest_km is not None:
        drivers.append(
            f"nearest LIVE weather {nearest_wx.get('id')} @ {nearest_km:.0f} km "
            f"(wind={wind}, humidity={humidity}, temp_c={temp})"
        )
    else:
        if nearest_wx_candidate and nearest_wx_candidate_km is not None:
            drivers.append(
                f"nearest LIVE weather is {nearest_wx_candidate_km:.0f} km away, "
                f"beyond max_weather_km={max_weather_km:.0f}; context excluded"
            )
        else:
            drivers.append("no LIVE weather pin available for context")
    if include_air and nearest_air is None:
        if nearest_air_candidate and nearest_air_candidate_km is not None:
            drivers.append(
                f"nearest LIVE air pin is {nearest_air_candidate_km:.0f} km away, "
                f"beyond max_air_km={max_air_km:.0f}; context excluded"
            )
        else:
            drivers.append("no LIVE air pin available for optional context")

    top_b = products._num_value(live_fire[0], "brightness_k") if live_fire else 0.0
    top_ha = products._num_value(live_effis[0], "area_ha") if live_effis else 0.0
    bits = []
    if live_fire:
        bits.append(f"{len(live_fire)} LIVE FIRMS detection(s); brightest {top_b:.0f} K")
    if live_effis:
        bits.append(f"{len(live_effis)} LIVE EFFIS polygon(s); largest {top_ha:.0f} ha")
    attr_parts = []
    if live_fire:
        attr_parts.append("NASA FIRMS VIIRS — cite NASA FIRMS / disclaimer")
    if live_effis:
        attr_parts.append("Copernicus EFFIS / EMS — CC BY 4.0, cite Copernicus EMS / JRC")

    payload: dict[str, Any] = {
        "ok": True,
        "capability_id": "atlas.fire.weather@v1",
        "sku": "atlas.fire.weather@v1",
        "generated_at": utc_now(),
        "bbox": {"west": west, "south": south, "east": east, "north": north},
        "artifact_type": "evidence_snapshot",
        "summary": (
            "Fire + weather evidence snapshot: "
            + "; ".join(bits)
            + f" at {alat:.2f},{alon:.2f}. "
            "This is source-attributed context, not a fire perimeter, forecast, "
            "risk rating, or evacuation order. FIRMS and EFFIS are different products "
            "and are listed separately."
        ),
        "drivers": drivers,
        "evidence": {
            "live_fire_detection_count": len(live_fire),
            "returned_detection_count": len(hotspots),
            "live_effis_count": len(live_effis),
            "returned_effis_count": len(effis_fires),
            "nearby_weather_available": bool(nearest_wx),
        },
        "limitations": [
            "FIRMS reports satellite thermal anomalies; detections are not confirmed incident perimeters.",
            "EFFIS current-fire polygons are Copernicus EMS / JRC products (CC BY 4.0), not FIRMS pixels.",
            "Weather and optional air context are included only within their declared distance bounds.",
            "Independent operational validation is required.",
        ],
        "hotspots": hotspots,
        "hotspot_count": len(live_fire),
        "effis_fires": effis_fires,
        "effis_count": len(live_effis),
        "weather": products._citation(nearest_wx) if nearest_wx else None,
        "weather_distance_km": round(nearest_km, 1) if nearest_wx and nearest_km is not None else None,
        "max_weather_km": max_weather_km,
        "nearest_weather_candidate": (
            products._citation(nearest_wx_candidate) if nearest_wx_candidate else None
        ),
        "nearest_weather_candidate_distance_km": (
            round(nearest_wx_candidate_km, 1)
            if nearest_wx_candidate_km is not None else None
        ),
        "air": products._citation(nearest_air) if nearest_air else None,
        "air_distance_km": round(air_km, 1) if nearest_air and air_km is not None else None,
        "max_air_km": max_air_km,
        "nearest_air_candidate": (
            products._citation(nearest_air_candidate) if nearest_air_candidate else None
        ),
        "nearest_air_candidate_distance_km": (
            round(nearest_air_candidate_km, 1)
            if nearest_air_candidate_km is not None else None
        ),
        "attribution": " · ".join(attr_parts),
    }
    payload["receipt"] = products.make_receipt(payload, capability_id="atlas.fire.weather@v1")
    return payload


def situation_brief(data: dict[str, Any], stations: list[dict[str, Any]]) -> dict[str, Any]:
    """``atlas.situation.brief@v1`` — multi-layer scored brief with citations."""
    bbox = products._parse_bbox(data)
    if bbox is None:
        return {
            "ok": False,
            "capability_id": "atlas.situation.brief@v1",
            "refuse_reason": "west/south/east/north bbox required",
        }
    west, south, east, north = bbox
    preset_key = str(data.get("preset") or "").strip().lower() or None
    if preset_key is not None and preset_key not in products.SITUATION_BRIEF_PRESETS:
        # A misspelled desk must not silently fall through to the 21-layer default:
        # the buyer would be billed for an answer about a scope they did not ask for.
        return {
            "ok": False,
            "capability_id": "atlas.situation.brief@v1",
            "refuse_reason": (
                "unknown preset: " + preset_key + "; known presets are "
                + ", ".join(sorted(products.SITUATION_BRIEF_PRESETS))
            ),
            "bbox": {"west": west, "south": south, "east": east, "north": north},
        }
    preset = products.SITUATION_BRIEF_PRESETS.get(preset_key) if preset_key else None
    layers = products._normalize_layer_list(data.get("layers"))
    # An explicit layer list wins, but then the preset's scope sentence no longer
    # describes the answer — so the preset is reported as overridden rather than
    # echoed as if it had shaped the brief.
    preset_overridden = bool(layers) and preset is not None
    if preset_overridden:
        preset = None
    if not layers and preset is not None:
        layers = [k for k in preset["layers"] if k in LAYER_META]
    if not layers:
        # P0/P1 hazard layers that are bbox-local. Not spacewx/geomag (planetary
        # pin) or argo (ocean float) — those are not a site brief.
        layers = [k for k in products.SITUATION_BRIEF_DEFAULT_LAYERS if k in LAYER_META]
    try:
        max_citations = int(data.get("max_citations") or 24)
    except (TypeError, ValueError):
        max_citations = 24
    max_citations = max(4, min(max_citations, 48))

    layer_set = set(layers)
    inside = products._stations_in_bbox(
        stations, west=west, south=south, east=east, north=north, layers=layer_set
    )
    with_reading = [
        s for s in inside if s.get("has_reading") or (isinstance(s.get("values"), dict) and s.get("values"))
    ]
    live = [s for s in with_reading if s.get("live")]

    coverage: dict[str, dict[str, int]] = {}
    for layer in layers:
        subset = [s for s in inside if s.get("layer") == layer]
        coverage[layer] = {
            "pins": len(subset),
            "with_reading": sum(
                1
                for s in subset
                if s.get("has_reading") or (isinstance(s.get("values"), dict) and s.get("values"))
            ),
            "live": sum(1 for s in subset if s.get("live")),
        }

    if not live:
        return {
            "ok": False,
            "capability_id": "atlas.situation.brief@v1",
            "refuse_reason": "no LIVE readings with values in bbox for requested layers",
            "bbox": {"west": west, "south": south, "east": east, "north": north},
            "layers": layers,
            # A desk that gets nothing must still be told which desk it asked for:
            # this refusal is the coverage answer, and it is not billed.
            "preset": preset_key if preset is not None else None,
            "preset_scope": preset["scope"] if preset is not None else None,
            "coverage": coverage,
        }

    # Rank citations: LIVE + hazard layers first, then brightness/magnitude/area.
    _HAZARD = {
        "fire", "effis", "flood", "lightning", "alerts", "events", "volcano",
        "quake", "jamming", "radiation", "traffic",
    }

    def _rank(s: dict[str, Any]) -> tuple[int, int, float, str]:
        layer = str(s.get("layer") or "")
        live_b = 1 if s.get("live") else 0
        haz = 1 if layer in _HAZARD else 0
        vals = s.get("values") if isinstance(s.get("values"), dict) else {}
        weight = 0.0
        for key in (
            "brightness_k", "magnitude", "severity_score", "cpm", "wind_mps",
            "area_ha", "energy_fj",
        ):
            try:
                raw = vals.get(key)
                if raw is not None:
                    weight = max(weight, float(raw))
            except (TypeError, ValueError):
                pass
        return (-live_b, -haz, -weight, str(s.get("id") or ""))

    ranked = sorted(with_reading, key=_rank)
    citations = [products._citation(s) for s in ranked[:max_citations]]

    drivers: list[str] = []
    score = 35
    live_layers = {str(s.get("layer")) for s in live}
    score += min(25, len(live_layers) * 6)
    drivers.append(f"{len(live)} LIVE reading(s) across {len(live_layers)} layer(s)")

    for layer in (
        "fire", "effis", "flood", "lightning", "alerts", "events", "volcano",
        "quake", "jamming", "radiation",
    ):
        n = coverage.get(layer, {}).get("live", 0)
        if n:
            score += min(12, 4 + n)
            drivers.append(f"{layer}: {n} LIVE pin(s) in bbox")

    # Cross-layer links (explicit, evidence-bound — not forecasts).
    if coverage.get("fire", {}).get("live") and coverage.get("weather", {}).get("live"):
        drivers.append("fire + weather both LIVE in bbox — fused wildfire context available")
        score += 5
    if coverage.get("effis", {}).get("live") and coverage.get("weather", {}).get("live"):
        drivers.append("EFFIS + weather both LIVE in bbox — Copernicus fire context available")
        score += 5
    if coverage.get("fire", {}).get("live") and coverage.get("effis", {}).get("live"):
        drivers.append("FIRMS + EFFIS both LIVE — two independent fire products, listed separately")
        score += 3
    if coverage.get("flood", {}).get("live") and coverage.get("river", {}).get("live"):
        flood_label = "flood alerts"
        if any(
            s.get("claim_class") == "surveyed_flood_threshold_exceedance"
            for s in live
        ):
            flood_label = "flood evidence"
        drivers.append(f"{flood_label} + river gauges both LIVE — hydrology pairing (not a flood model)")
        score += 4
    if coverage.get("lightning", {}).get("live") and coverage.get("fire", {}).get("live"):
        drivers.append(
            "lightning + fire both LIVE in bbox — co-presence only, not an ignition claim"
        )
        score += 3
    if coverage.get("quake", {}).get("live") and (
        coverage.get("tide", {}).get("live") or coverage.get("marine", {}).get("live")
    ):
        drivers.append("quake + coastal/marine LIVE — coastal situational pairing")
        score += 4
    if coverage.get("jamming", {}).get("live") and coverage.get("traffic", {}).get("live"):
        drivers.append("GNSS jamming + traffic LIVE — interference vs mobility pairing")
        score += 4

    sim_only = [s for s in with_reading if not s.get("live")]
    if sim_only and not live:
        pass  # already refused
    elif sim_only:
        drivers.append(f"{len(sim_only)} SIM pin(s) present — not used for score")

    score = max(0, min(100, score))

    payload: dict[str, Any] = {
        "ok": True,
        "capability_id": "atlas.situation.brief@v1",
        "sku": "atlas.situation.brief@v1",
        "generated_at": utc_now(),
        "bbox": {"west": west, "south": south, "east": east, "north": north},
        "layers": layers,
        "preset": preset_key if preset is not None else None,
        "preset_scope": preset["scope"] if preset is not None else None,
        "preset_overridden": preset_key if preset_overridden else None,
        "score": score,
        "summary": (
            (f"{preset_key} brief" if preset is not None else "Situation brief")
            + f": score {score}/100 from {len(live)} LIVE citation(s) "
            + f"in bbox across {len(live_layers)} layer(s). Not a forecast or insurance trigger."
        ),
        "drivers": drivers,
        "coverage": coverage,
        "citations": citations,
        "citation_count": len(citations),
        "live_count": len(live),
    }
    payload["receipt"] = products.make_receipt(payload, capability_id="atlas.situation.brief@v1")
    return payload


def _border_direction(device_id: str) -> str | None:
    sid = str(device_id or "")
    if sid.startswith("cbp-wait-"):
        return "us_bound"
    if sid.startswith("cbsa-wait-"):
        return "canada_bound"
    return None


def _border_direction_preference(raw: Any) -> str | None:
    text = str(raw or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not text:
        return None
    if text in {"us", "usa", "us_bound", "into_us", "cbp", "united_states"}:
        return "us_bound"
    if text in {"ca", "canada", "canada_bound", "into_canada", "cbsa"}:
        return "canada_bound"
    return None


def _border_age_sec(station: dict[str, Any], *, now: float | None = None) -> float | None:
    values = station.get("values") if isinstance(station.get("values"), dict) else {}
    published = values.get("source_published_unix")
    if not isinstance(published, (int, float)):
        return None
    age = float((now if now is not None else time.time()) - float(published))
    return round(age, 1) if age >= 0 else None


def _border_wait_minutes(values: dict[str, Any], key: str) -> float | None:
    raw = values.get(key)
    if isinstance(raw, (int, float)) and math.isfinite(float(raw)) and 0 <= float(raw) <= 1440:
        return float(raw)
    return None


def _border_verdict(port_open: float | None, decision: float | None) -> str:
    if port_open == 0:
        return "try_alt"
    if decision is None:
        return "unknown"
    if decision <= _BORDER_GO_NOW_MAX:
        return "go_now"
    if decision <= _BORDER_CONSIDER_MAX:
        return "consider_wait"
    return "try_alt"


def _border_live_pins(stations: list[dict[str, Any]]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for station in stations:
        if not isinstance(station, dict):
            continue
        if station.get("layer") != "border_wait":
            continue
        if not station.get("live"):
            continue
        values = station.get("values") if isinstance(station.get("values"), dict) else {}
        if not values:
            continue
        if _border_direction(str(station.get("id") or "")) is None:
            continue
        out.append(station)
    return out


def _border_row(
    station: dict[str, Any],
    *,
    sort_by: str,
    distance_km: float | None = None,
    now: float | None = None,
) -> dict[str, Any]:
    values = station.get("values") if isinstance(station.get("values"), dict) else {}
    device_id = str(station.get("id") or "")
    direction = _border_direction(device_id) or "unknown"
    passenger_min = _border_wait_minutes(values, "passenger_delay_min")
    commercial_min = _border_wait_minutes(values, "commercial_delay_min")
    decision = commercial_min if sort_by == "commercial_min" or passenger_min is None else passenger_min
    port_open = values.get("port_open")
    port_open_f = float(port_open) if isinstance(port_open, (int, float)) else None
    lanes: dict[str, Any] | None = None
    if direction == "us_bound":
        lanes = {}
        for key in (
            "passenger_lanes_open",
            "commercial_lanes_open",
            "pedestrian_lanes_open",
            "pedestrian_delay_min",
        ):
            if isinstance(values.get(key), (int, float)):
                lanes[key] = values[key]
        if not lanes:
            lanes = None
    honesty = (
        "CBP estimated waits for traffic entering the United States; map position approximate."
        if direction == "us_bound"
        else "CBSA estimated waits for traffic entering Canada only; U.S.-bound columns unused; no lane counts."
    )
    row: dict[str, Any] = {
        "crossing_id": device_id,
        "direction": direction,
        "label": station.get("label") or station.get("place") or device_id,
        "place": station.get("place"),
        "lat": station.get("lat"),
        "lon": station.get("lon"),
        "passenger_min": passenger_min,
        "commercial_min": commercial_min,
        "port_open": port_open_f,
        "lanes": lanes,
        "age_sec": _border_age_sec(station, now=now),
        "verdict": _border_verdict(port_open_f, decision),
        "honesty": honesty,
        "source": station.get("source"),
    }
    if distance_km is not None:
        row["distance_km"] = round(distance_km, 1)
    return row


def border_wait_brief(data: dict[str, Any], stations: list[dict[str, Any]]) -> dict[str, Any]:
    """``atlas.border.wait.brief@v1`` — CBP/CBSA wait desk with tabular verdict."""
    crossing_id = str(data.get("crossing_id") or data.get("device_id") or "").strip()
    point = products._parse_query_point(data)
    direction_pref = _border_direction_preference(data.get("direction") or data.get("direction_preference"))
    try:
        max_alt_km = float(
            _BORDER_DEFAULT_ALT_KM if data.get("max_alt_km") is None else data.get("max_alt_km")
        )
    except (TypeError, ValueError):
        max_alt_km = _BORDER_DEFAULT_ALT_KM
    max_alt_km = max(1.0, min(max_alt_km, _BORDER_MAX_ALT_KM))

    query: dict[str, Any] = {
        "crossing_id": crossing_id or None,
        "direction": direction_pref,
        "max_alt_km": max_alt_km,
    }
    if point is not None:
        query["lat"], query["lon"] = point

    sort_by = data.get("sort_by", "passenger_min")
    if sort_by not in ("passenger_min", "commercial_min"):
        return {
            "ok": False,
            "capability_id": "atlas.border.wait.brief@v1",
            "refuse_reason": "sort_by must be passenger_min or commercial_min",
            "query": query,
        }
    query["sort_by"] = sort_by

    if not crossing_id and point is None:
        return {
            "ok": False,
            "capability_id": "atlas.border.wait.brief@v1",
            "refuse_reason": "crossing_id or lat/lon required",
            "query": query,
        }

    live = _border_live_pins(stations)
    if direction_pref is not None:
        live = [s for s in live if _border_direction(str(s.get("id") or "")) == direction_pref]
    if not live:
        return {
            "ok": False,
            "capability_id": "atlas.border.wait.brief@v1",
            "refuse_reason": (
                "no LIVE CBP/CBSA border wait readings"
                + (f" for direction={direction_pref}" if direction_pref else "")
                + "; refuse rather than invent a green crossing"
            ),
            "query": query,
        }

    now = time.time()
    primary: dict[str, Any] | None = None
    primary_km: float | None = None

    if crossing_id:
        for station in live:
            if str(station.get("id") or "") == crossing_id:
                primary = station
                if point is not None:
                    try:
                        primary_km = products._haversine_km(
                            point[0], point[1], float(station["lat"]), float(station["lon"])
                        )
                    except (TypeError, ValueError, KeyError):
                        primary_km = None
                break
        if primary is None:
            return {
                "ok": False,
                "capability_id": "atlas.border.wait.brief@v1",
                "refuse_reason": f"crossing_id {crossing_id} has no LIVE border wait reading",
                "query": query,
            }
    else:
        assert point is not None
        for station in live:
            try:
                lat, lon = float(station["lat"]), float(station["lon"])
            except (TypeError, ValueError, KeyError):
                continue
            dist = products._haversine_km(point[0], point[1], lat, lon)
            if primary is None or primary_km is None or dist < primary_km:
                primary = station
                primary_km = dist
        if primary is None:
            return {
                "ok": False,
                "capability_id": "atlas.border.wait.brief@v1",
                "refuse_reason": "no LIVE border wait pin near query point",
                "query": query,
            }

    primary_row = _border_row(primary, sort_by=sort_by, distance_km=primary_km, now=now)
    try:
        plat, plon = float(primary["lat"]), float(primary["lon"])
    except (TypeError, ValueError, KeyError):
        return {
            "ok": False,
            "capability_id": "atlas.border.wait.brief@v1",
            "refuse_reason": "selected crossing missing coordinates",
            "query": query,
        }

    alts: list[dict[str, Any]] = []
    for station in live:
        sid = str(station.get("id") or "")
        if sid == primary_row["crossing_id"]:
            continue
        if _border_direction(sid) != primary_row["direction"]:
            # Alternatives stay same-bound; CBP and CBSA answer different questions.
            continue
        try:
            dist = products._haversine_km(plat, plon, float(station["lat"]), float(station["lon"]))
        except (TypeError, ValueError, KeyError):
            continue
        if dist > max_alt_km:
            continue
        alts.append(_border_row(station, sort_by=sort_by, distance_km=dist, now=now))
    alts.sort(
        key=lambda row: (
            sort_by == "commercial_min" and row["port_open"] == 0,
            float("inf") if row[sort_by] is None else row[sort_by],
            float(row.get("distance_km") or 0.0),
            str(row.get("crossing_id") or ""),
        )
    )
    alts = alts[:8]

    sources = []
    for row in (primary_row, *alts):
        src = row.get("source")
        if isinstance(src, str) and src and src not in sources:
            sources.append(src)

    verdict_basis = "commercial" if sort_by == "commercial_min" else "passenger (else commercial)"
    payload: dict[str, Any] = {
        "ok": True,
        "capability_id": "atlas.border.wait.brief@v1",
        "sku": "atlas.border.wait.brief@v1",
        "generated_at": utc_now(),
        "query": query,
        "crossing_id": primary_row["crossing_id"],
        "direction": primary_row["direction"],
        "passenger_min": primary_row["passenger_min"],
        "commercial_min": primary_row["commercial_min"],
        "lanes": primary_row["lanes"],
        "port_open": primary_row["port_open"],
        "age_sec": primary_row["age_sec"],
        "verdict": primary_row["verdict"],
        "distance_km": primary_row.get("distance_km"),
        "label": primary_row["label"],
        "place": primary_row["place"],
        "alts": [
            {
                "crossing_id": alt["crossing_id"],
                "direction": alt["direction"],
                "passenger_min": alt["passenger_min"],
                "commercial_min": alt["commercial_min"],
                "lanes": alt["lanes"],
                "age_sec": alt["age_sec"],
                "verdict": alt["verdict"],
                "distance_km": alt["distance_km"],
                "label": alt["label"],
            }
            for alt in alts
        ],
        "sources": sources,
        "limitations": [
            "CBP waits are U.S.-bound only; CBSA waits are Canada-bound only — never merge them into one queue.",
            "CBSA publishes no lane counts; a null lane field is honesty, not a closed lane.",
            "Delays are agency estimates at approximate map positions; not a crossing order or ETA guarantee.",
            f"Verdict uses fixed {verdict_basis} minute thresholds: "
            f"go_now ≤{_BORDER_GO_NOW_MAX:.0f}, consider_wait ≤{_BORDER_CONSIDER_MAX:.0f}, else try_alt.",
        ],
        "summary": (
            f"{primary_row['label']}: {primary_row['direction']} "
            f"passenger_min={primary_row['passenger_min']}, "
            f"commercial_min={primary_row['commercial_min']}, "
            f"verdict={primary_row['verdict']}."
        ),
    }
    payload["receipt"] = products.make_receipt(payload, capability_id="atlas.border.wait.brief@v1")
    products.remember_receipt(payload["receipt"])
    payload["receipt_url"], payload["verifier_url"] = products._receipt_links(payload["receipt"])
    return payload


def _fire_radius_km(data: dict[str, Any]) -> float | None:
    raw = data.get("radius_km")
    if raw is None:
        return _FIRE_NEAR_DEFAULT_KM
    try:
        radius = float(raw)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(radius) or radius <= 0:
        return None
    return max(1.0, min(radius, _FIRE_NEAR_MAX_KM))


def _incident_acres(values: dict[str, Any]) -> float | None:
    """NIFC stores hectares; the desk answers in acres as published by WFIGS."""
    if isinstance(values.get("acres"), (int, float)) and float(values["acres"]) >= 0:
        return round(float(values["acres"]), 1)
    area_ha = values.get("area_ha")
    if isinstance(area_ha, (int, float)) and float(area_ha) >= 0:
        return round(float(area_ha) / _ACRE_TO_HA, 1)
    return None


def _fire_risk_band(incidents: list[dict[str, Any]]) -> str:
    if not incidents:
        return "none"
    closest = min(float(row["distance_km"]) for row in incidents)
    if closest <= _FIRE_ACTIVE_CLOSE_KM:
        return "active_close"
    return "nearby"


def fire_incident_near(data: dict[str, Any], stations: list[dict[str, Any]]) -> dict[str, Any]:
    """``atlas.fire.incident.near@v1`` — NIFC incidents near a point (not FIRMS)."""
    point = products._parse_query_point(data)
    radius_km = _fire_radius_km(data)
    include_colocated = bool(data.get("include_colocated") or data.get("include_colocated_counts"))
    try:
        limit = int(data.get("limit") or 24)
    except (TypeError, ValueError):
        limit = 24
    limit = max(1, min(limit, 80))

    if point is None:
        return {
            "ok": False,
            "capability_id": "atlas.fire.incident.near@v1",
            "refuse_reason": "lat and lon are required",
        }
    if radius_km is None:
        return {
            "ok": False,
            "capability_id": "atlas.fire.incident.near@v1",
            "refuse_reason": "radius_km must be a positive number",
            "query": {"lat": point[0], "lon": point[1]},
        }

    lat, lon = point
    query = {
        "lat": lat,
        "lon": lon,
        "radius_km": radius_km,
        "include_colocated": include_colocated,
        "limit": limit,
    }

    live_incidents = [
        station
        for station in stations
        if isinstance(station, dict)
        and station.get("layer") == "wildfire_incidents"
        and station.get("live")
        and station.get("online") is not False
        and (station.get("values") or station.get("has_reading"))
    ]
    if not live_incidents:
        return {
            "ok": False,
            "capability_id": "atlas.fire.incident.near@v1",
            "refuse_reason": (
                "NIFC WFIGS wildfire incident feed offline or stale; "
                "refuse rather than report no fire"
            ),
            "query": query,
            "limitations": [
                "NIFC current incidents are not FIRMS satellite hotspots and not BC Wildfire perimeters.",
            ],
        }

    incidents: list[dict[str, Any]] = []
    for station in live_incidents:
        if str(station.get("id") or "") == "nifc-wfigs-01":
            # Cluster parent is inventory evidence, not a distance-ranked incident.
            continue
        try:
            slat, slon = float(station["lat"]), float(station["lon"])
        except (TypeError, ValueError, KeyError):
            continue
        dist = products._haversine_km(lat, lon, slat, slon)
        if dist > radius_km:
            continue
        values = station.get("values") if isinstance(station.get("values"), dict) else {}
        contained = values.get("percent_contained")
        contained_f = (
            float(contained)
            if isinstance(contained, (int, float)) and 0 <= float(contained) <= 100
            else None
        )
        incidents.append(
            {
                "event_id": station.get("event_id") or values.get("event_id"),
                "name": station.get("title") or station.get("label") or station.get("id"),
                "acres": _incident_acres(values),
                "area_ha": values.get("area_ha"),
                "percent_contained": contained_f,
                "distance_km": round(dist, 1),
                "lat": slat,
                "lon": slon,
                "state": station.get("state") or values.get("state"),
                "claim_class": station.get("claim_class") or values.get("claim_class"),
                "source": station.get("source"),
            }
        )
    incidents.sort(key=lambda row: (float(row["distance_km"]), str(row.get("event_id") or "")))
    incidents = incidents[:limit]

    colocated: dict[str, Any] | None = None
    if include_colocated:
        counts = {"firms": 0, "effis": 0, "smoke": 0}
        for station in stations:
            if not isinstance(station, dict) or not station.get("live"):
                continue
            layer = str(station.get("layer") or "")
            if layer not in {"fire", "effis", "smoke"}:
                continue
            try:
                slat, slon = float(station["lat"]), float(station["lon"])
            except (TypeError, ValueError, KeyError):
                continue
            if products._haversine_km(lat, lon, slat, slon) > radius_km:
                continue
            if layer == "fire":
                counts["firms"] += 1
            elif layer == "effis":
                counts["effis"] += 1
            else:
                counts["smoke"] += 1
        colocated = {
            **counts,
            "note": (
                "Optional colocated counts only; FIRMS/EFFIS/HMS are not NIFC incidents "
                "and are listed separately."
            ),
        }

    sources: list[str] = []
    for station in live_incidents:
        src = station.get("source")
        if isinstance(src, str) and src and src not in sources:
            sources.append(src)
    for row in incidents:
        src = row.get("source")
        if isinstance(src, str) and src and src not in sources:
            sources.append(src)

    risk_band = _fire_risk_band(incidents)
    payload: dict[str, Any] = {
        "ok": True,
        "capability_id": "atlas.fire.incident.near@v1",
        "sku": "atlas.fire.incident.near@v1",
        "generated_at": utc_now(),
        "query": query,
        "risk_band": risk_band,
        "incident_count": len(incidents),
        "incidents": [
            {
                "event_id": row.get("event_id"),
                "name": row.get("name"),
                "acres": row.get("acres"),
                "percent_contained": row.get("percent_contained"),
                "distance_km": row.get("distance_km"),
                "lat": row.get("lat"),
                "lon": row.get("lon"),
                "state": row.get("state"),
            }
            for row in incidents
        ],
        "sources": sources,
        "limitations": [
            "NIFC WFIGS current incidents are published dispatch points — not FIRMS hotspots, "
            "not EFFIS polygons, and not BC Wildfire perimeters.",
            "Size and percent contained are the incident's own report; absent fields stay null.",
            "risk_band uses distance only (active_close ≤ "
            f"{_FIRE_ACTIVE_CLOSE_KM:.0f} km, nearby otherwise, none if empty) — "
            "not a forecast, perimeter, or evacuation order.",
        ],
        "summary": (
            f"{len(incidents)} NIFC incident(s) within {radius_km:.0f} km of "
            f"{lat:.4f},{lon:.4f}; risk_band={risk_band}."
        ),
    }
    if colocated is not None:
        payload["colocated_counts"] = colocated
    payload["receipt"] = products.make_receipt(payload, capability_id="atlas.fire.incident.near@v1")
    products.remember_receipt(payload["receipt"])
    payload["receipt_url"], payload["verifier_url"] = products._receipt_links(payload["receipt"])
    return payload


# Imported last on purpose: this code reads products's state, settings and helpers at
# call time (where tests patch them), and either module may load first.
from .. import products as products  # noqa: E402
