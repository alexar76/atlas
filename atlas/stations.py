"""Known geographic anchors for GAIA live relays and simulators.

Buyers cannot pass lat/lon into GAIA invoke — anchors are operator-configured.
ATLAS maps those env defaults (and documented station sites) so the UI can place
pins. Quake events carry real lat/lon in the reading itself.

Honesty (same rule as GAIA Fleet.status): a pin is LIVE only when the upstream
device carries a provenance ``source`` URL/licence. Simulators have none.
Catalog ``mode`` is the intended class; fleet ``source`` is the ground truth.
"""

from __future__ import annotations

from typing import Any

from .extra_sensors import atlas_catalog_entries as extra_sensor_entries
from .om_mesh import atlas_catalog_entries
from .sc_mesh import atlas_catalog_entries as sc_mesh_catalog_entries
from .p4_networks import DART_STATIONS, RADNET_STATIONS

# Demo campus for GAIA simulators (no real lat/lon on the devices — map-only anchor).
_DEMO_LAT = 46.9480
_DEMO_LON = 7.4474

# layer keys: weather | air | tide | river | marine | grid | quake | energy |
# fire | radiation | jamming | traffic | ais | tsunami | …
# mode: live = public-API relay · sim = physics simulator (no upstream source)
STATION_CATALOG: dict[str, dict[str, Any]] = {
    # ── LIVE relays ───────────────────────────────────────────────────────
    "om-wx-01": {
        "layer": "weather",
        "label": "Open-Meteo Weather",
        "capability": "gaia.weather.read@v1",
        "lat": 52.52,
        "lon": 13.41,
        "place": "Berlin",
        "kind": "point",
        "mode": "live",
    },
    "nws-01": {
        "layer": "weather",
        "label": "NWS Station",
        "capability": "gaia.weather.read@v1",
        "lat": 40.7789,
        "lon": -73.9692,
        "place": "Central Park, NYC (KNYC)",
        "kind": "point",
        "mode": "live",
    },
    "om-aq-01": {
        "layer": "air",
        "label": "Open-Meteo Air Quality",
        "capability": "gaia.air.read@v1",
        "lat": 52.52,
        "lon": 13.41,
        "place": "Berlin",
        "kind": "point",
        "mode": "live",
    },
    "osm-01": {
        "layer": "air",
        "label": "openSenseMap Box",
        "capability": "gaia.air.read@v1",
        "lat": 52.5200,
        "lon": 13.4050,
        "place": "Berlin senseBox",
        "kind": "point",
        "mode": "live",
    },
    "sta-01": {
        "layer": "air",
        "label": "SensorThings",
        "capability": "gaia.air.read@v1",
        "lat": 52.5163,
        "lon": 13.3777,
        "place": "Berlin (SensorThings)",
        "kind": "point",
        "mode": "live",
    },
    "noaa-tide-01": {
        "layer": "tide",
        "label": "NOAA CO-OPS Tide",
        "capability": "gaia.tide.read@v1",
        "lat": 40.7006,
        "lon": -74.0142,
        "place": "The Battery, NYC",
        "kind": "point",
        "mode": "live",
    },
    "uk-grid-01": {
        "layer": "grid",
        "label": "UK Carbon Intensity",
        "capability": "gaia.grid.read@v1",
        "lat": 54.0,
        "lon": -2.0,
        "place": "United Kingdom",
        "kind": "region",
        "mode": "live",
    },
    "usgs-quake-01": {
        "layer": "quake",
        "label": "USGS Earthquake",
        "capability": "gaia.quake.read@v1",
        # Event coordinates come from the reading; catalog coords are fallback.
        "lat": 0.0,
        "lon": 0.0,
        "place": "Latest event",
        "kind": "event",
        "mode": "live",
    },
    "usgs-river-01": {
        "layer": "river",
        "label": "USGS River · Potomac at Little Falls",
        "capability": "gaia.river.read@v1",
        "lat": 38.9495,
        "lon": -77.1275,
        "place": "Potomac River, MD/DC",
        "kind": "point",
        "mode": "live",
    },
    "ndbc-01": {
        "layer": "marine",
        "label": "NDBC Buoy 44025 · NY Bight",
        "capability": "gaia.marine.read@v1",
        "lat": 40.251,
        "lon": -73.164,
        "place": "New York Bight",
        "kind": "point",
        "mode": "live",
    },
    "om-marine-01": {
        "layer": "marine",
        "label": "Open-Meteo Marine · NYC Harbor",
        "capability": "gaia.marine.read@v1",
        "lat": 40.70,
        "lon": -74.01,
        "place": "New York Harbor",
        "kind": "point",
        "mode": "live",
    },
    "cdip-pointreyes-01": {
        "layer": "marine",
        "label": "CDIP · Point Reyes",
        "capability": "gaia.marine.read@v1",
        "lat": 37.9415,
        "lon": -123.4645,
        "place": "Point Reyes, CA (CDIP/Scripps · acknowledge USACE sponsorship)",
        "kind": "point",
        "mode": "live",
    },
    "cdip-santamonica-01": {
        "layer": "marine",
        "label": "CDIP · Santa Monica",
        "capability": "gaia.marine.read@v1",
        "lat": 33.8599,
        "lon": -118.6411,
        "place": "Santa Monica Bay, CA (CDIP)",
        "kind": "point",
        "mode": "live",
    },
    "cdip-torreypines-01": {
        "layer": "marine",
        "label": "CDIP · Torrey Pines",
        "capability": "gaia.marine.read@v1",
        "lat": 32.9300,
        "lon": -117.3920,
        "place": "Torrey Pines Outer, CA (CDIP)",
        "kind": "point",
        "mode": "live",
    },
    "cdip-capemendocino-01": {
        "layer": "marine",
        "label": "CDIP · Cape Mendocino",
        "capability": "gaia.marine.read@v1",
        "lat": 40.2915,
        "lon": -124.7475,
        "place": "Cape Mendocino, CA (CDIP)",
        "kind": "point",
        "mode": "live",
    },
    "cdip-pointsur-01": {
        "layer": "marine",
        "label": "CDIP · Point Sur",
        "capability": "gaia.marine.read@v1",
        "lat": 36.3416,
        "lon": -122.1096,
        "place": "Point Sur, CA (CDIP)",
        "kind": "point",
        "mode": "live",
    },
    "icos-htm-01": {
        "layer": "ghg",
        "label": "ICOS · Hyltemossa",
        "capability": "gaia.ghg.read@v1",
        "lat": 56.0976,
        "lon": 13.4189,
        "place": "Hyltemossa, SE (ICOS ATC NRT CO₂ · CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    "icos-zsf-01": {
        "layer": "ghg",
        "label": "ICOS · Zugspitze",
        "capability": "gaia.ghg.read@v1",
        "lat": 47.4165,
        "lon": 10.9796,
        "place": "Zugspitze, DE (ICOS ATC NRT CO₂ · CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    "icos-lin-01": {
        "layer": "ghg",
        "label": "ICOS · Lindenberg",
        "capability": "gaia.ghg.read@v1",
        "lat": 52.1663,
        "lon": 14.1226,
        "place": "Lindenberg, DE (ICOS ATC NRT CO₂ · CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    # Free-to-commercialize open relays (+ own edge feeders)
    "firms-fire-01": {
        "layer": "fire",
        "label": "NASA FIRMS Fire",
        "capability": "gaia.fire.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "VIIRS active-fire cluster (map expands hotspots)",
        "kind": "event",
        "mode": "live",
    },
    "safecast-01": {
        "layer": "radiation",
        "label": "Safecast Radiation",
        "capability": "gaia.radiation.read@v1",
        "lat": 37.42,
        "lon": 141.03,
        "place": "Fukushima region (default anchor)",
        "kind": "event",
        "mode": "live",
    },
    "cybernews-jam-01": {
        "layer": "jamming",
        "label": "CyberNews GNSS Jamming",
        "capability": "gaia.jamming.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Latest interference event",
        "kind": "event",
        "mode": "live",
    },
    "gnss-euref-01": {
        "layer": "gnss",
        "label": "EUREF GNSS Integrity Network",
        "capability": "gaia.gnss.integrity.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "EPN station inventory · delivery-path integrity · CC BY 4.0",
        "kind": "event",
        "mode": "live",
    },
    "gnss-ga-01": {
        "layer": "gnss",
        "label": "Geoscience Australia GNSS Network",
        "capability": "gaia.gnss.integrity.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Public station metadata · CC BY 3.0 Australia",
        "kind": "event",
        "mode": "live",
    },
    "feeder-adsb-01": {
        "layer": "traffic",
        "label": "Edge ADS-B Feeder",
        "capability": "gaia.adsb.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Own dump1090 (offline until ingest)",
        "kind": "event",
        "mode": "live",
    },
    "feeder-ais-01": {
        "layer": "traffic",
        "label": "Edge AIS Feeder",
        "capability": "gaia.ais.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Own AIS receiver (offline until ingest)",
        "kind": "event",
        "mode": "live",
    },
    "feeder-iot-01": {
        "layer": "iot",
        "label": "Edge IoT Feeder",
        "capability": "gaia.iot.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Own IoT / Tasmota / TTN (offline until ingest)",
        "kind": "event",
        "mode": "live",
    },
    # ── P0 ATLAS event layers ─────────────────────────────────────────────
    "eonet-01": {
        "layer": "events",
        "label": "NASA EONET Events",
        "capability": "gaia.events.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Open natural events (map expands hotspots)",
        "kind": "event",
        "mode": "live",
    },
    "swpc-01": {
        "layer": "spacewx",
        "label": "NOAA SWPC Space Weather",
        "capability": "gaia.spacewx.read@v1",
        "lat": 40.015,
        "lon": -105.270,
        "place": "Boulder · planetary Kp + OVATION aurora",
        "kind": "event",
        "mode": "live",
    },
    "glm-01": {
        "layer": "lightning",
        "label": "GOES GLM Lightning",
        "capability": "gaia.lightning.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "GLM-L2-LCFA flashes (NOAA NODD)",
        "kind": "event",
        "mode": "live",
    },
    "nws-alerts-01": {
        "layer": "alerts",
        "label": "NWS CAP Alerts",
        "capability": "gaia.alerts.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Active NWS alerts (CAP GeoJSON centroids)",
        "kind": "event",
        "mode": "live",
    },
    # ── P0 GAIA in-situ kinds ─────────────────────────────────────────────
    "sc-01": {
        "layer": "air",
        "label": "Sensor.Community",
        "capability": "gaia.air.read@v1",
        "lat": 52.52,
        "lon": 13.41,
        "place": "Berlin SDS011 default; pass lat/lon on gaia.air.read@v1 for any area (ODbL — cite Sensor.Community)",
        "kind": "point",
        "mode": "live",
    },
    "cwop-01": {
        "layer": "weather",
        "label": "CWOP / MADIS",
        "capability": "gaia.weather.read@v1",
        "lat": 40.22,
        "lon": -74.01,
        "place": "EW1156 (CWOP-only — no restricted mesonets)",
        "kind": "point",
        "mode": "live",
    },
    "argo-01": {
        "layer": "argo",
        "label": "Global Argo Active Float Network",
        "capability": "gaia.argo.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Official GDAC · active within 30 days · DOI 10.17882/42182",
        "kind": "event",
        "mode": "live",
    },
    "metno-01": {
        "layer": "weather",
        "label": "MET Norway METAR",
        "capability": "gaia.weather.read@v1",
        "lat": 60.1939,
        "lon": 11.1004,
        "place": "Oslo Gardermoen (ENGM) — CC BY 4.0 + NLOD",
        "kind": "point",
        "mode": "live",
    },
    "usgs-geomag-01": {
        "layer": "geomag",
        "label": "USGS Geomag Boulder",
        "capability": "gaia.geomag.read@v1",
        "lat": 40.1375,
        "lon": -105.2372,
        "place": "BOU observatory F (not INTERMAGNET)",
        "kind": "point",
        "mode": "live",
    },
    # ── P1 ────────────────────────────────────────────────────────────────
    "nws-flood-01": {
        "layer": "flood",
        "label": "NWS Flood Alerts",
        "capability": "gaia.flood.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Flood / flash-flood CAP (WaterWatch JSON retired)",
        "kind": "event",
        "mode": "live",
    },
    "effis-01": {
        "layer": "effis",
        "label": "Copernicus EFFIS",
        "capability": "gaia.effis.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Current fires (CC BY 4.0 — cite Copernicus EMS / JRC)",
        "kind": "event",
        "mode": "live",
    },
    "usgs-volcano-01": {
        "layer": "volcano",
        "label": "USGS Volcanoes",
        "capability": "gaia.volcano.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Elevated alert / aviation color",
        "kind": "event",
        "mode": "live",
    },
    "dwd-01": {
        "layer": "weather",
        "label": "DWD / Bright Sky",
        "capability": "gaia.weather.read@v1",
        "lat": 52.52,
        "lon": 13.41,
        "place": "Berlin SYNOP (DWD CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    "eccc-01": {
        "layer": "weather",
        "label": "ECCC MSC Ottawa",
        "capability": "gaia.weather.read@v1",
        "lat": 45.41,
        "lon": -75.68,
        "place": "Climate-hourly (End-use Licence + attribution)",
        "kind": "point",
        "mode": "live",
    },
    "aurn-01": {
        "layer": "air",
        "label": "Defra AURN Marylebone",
        "capability": "gaia.air.read@v1",
        "lat": 51.5225,
        "lon": -0.1546,
        "place": "MY1 (OGL — cite Defra UK-AIR)",
        "kind": "point",
        "mode": "live",
    },
    "geonet-01": {
        "layer": "quake",
        "label": "GeoNet NZ Earthquake",
        "capability": "gaia.quake.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "GNS Science GeoNet (CC BY 3.0 NZ)",
        "kind": "event",
        "mode": "live",
    },
    "uhslc-01": {
        "layer": "tide",
        "label": "UHSLC Honolulu",
        "capability": "gaia.tide.read@v1",
        "lat": 21.3069,
        "lon": -157.8583,
        "place": "UHSLC fast-delivery gauge 57",
        "kind": "point",
        "mode": "live",
    },
    "eia-01": {
        "layer": "grid",
        "label": "EIA US48 Demand",
        "capability": "gaia.grid.read@v1",
        "lat": 38.9,
        "lon": -77.0,
        "place": "Contiguous US hourly demand (cite EIA; no endorsement)",
        "kind": "point",
        "mode": "live",
    },
    "knmi-01": {
        "layer": "weather",
        "label": "KNMI De Bilt",
        "capability": "gaia.weather.read@v1",
        "lat": 52.1,
        "lon": 5.18,
        "place": "KNMI 10-min observations (CC BY 4.0 — cite KNMI)",
        "kind": "point",
        "mode": "live",
    },
    "openaq-01": {
        "layer": "air",
        "label": "OpenAQ Location",
        "capability": "gaia.air.read@v1",
        "lat": 40.70,
        "lon": -74.01,
        "place": "OpenAQ v3 latest (open data — API key required)",
        "kind": "point",
        "mode": "live",
    },
    # ── P2 (licence-pinned public relays) ─────────────────────────────────
    "fintraffic-ais-01": {
        "layer": "ais",
        "label": "Fintraffic AIS",
        "capability": "gaia.ais.public.read@v1",
        "lat": 60.1699,
        "lon": 24.9384,
        "place": "Finnish waters (CC BY 4.0 — credit Fintraffic; not own-edge AIS)",
        "kind": "event",
        "mode": "live",
    },
    "eccc-hydro-01": {
        "layer": "river",
        "label": "ECCC Hydrometric · Humber at Weston",
        "capability": "gaia.river.read@v1",
        "lat": 43.7008,
        "lon": -79.5183,
        "place": "Humber River at Weston, ON (End-use Licence + attribution)",
        "kind": "point",
        "mode": "live",
    },
    "fmi-01": {
        "layer": "weather",
        "label": "FMI Helsinki",
        "capability": "gaia.weather.read@v1",
        "lat": 60.1752,
        "lon": 24.9446,
        "place": "FMI open observations (CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    "nws-tsunami-01": {
        "layer": "tsunami",
        "label": "NWS Tsunami Alerts",
        "capability": "gaia.tsunami.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Tsunami CAP warning/watch/advisory (not a tide gauge)",
        "kind": "event",
        "mode": "live",
    },
    "smhi-hydro-01": {
        "layer": "river",
        "label": "SMHI Hydrology · Abisko",
        "capability": "gaia.river.read@v1",
        "lat": 68.1936,
        "lon": 19.9859,
        "place": "SMHI 15-min discharge (CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    # ── P3 (licence-pinned public relays) ─────────────────────────────────
    "nhc-cyclone-01": {
        "layer": "cyclone",
        "label": "NHC Tropical Cyclones",
        "capability": "gaia.cyclone.read@v1",
        "lat": 25.0,
        "lon": -70.0,
        "place": "NHC/CPHC CurrentStorms (U.S. PD — Atlantic + EPac + CPac, not JTWC)",
        "kind": "event",
        "mode": "live",
    },
    "emsc-01": {
        "layer": "quake",
        "label": "EMSC Earthquakes",
        "capability": "gaia.quake.read@v1",
        "lat": 45.0,
        "lon": 10.0,
        "place": "EMSC FDSN (CC BY 4.0 — cite EMSC; preliminary; not a USGS replacement)",
        "kind": "event",
        "mode": "live",
    },
    "ingv-01": {
        "layer": "quake",
        "label": "INGV Earthquakes",
        "capability": "gaia.quake.read@v1",
        "lat": 41.9,
        "lon": 12.5,
        "place": "INGV FDSN (CC BY 4.0 — cite INGV; Italy/regional; not USGS/EMSC replacement)",
        "kind": "event",
        "mode": "live",
    },
    "ea-flood-01": {
        "layer": "flood",
        "label": "EA Flood Warnings",
        "capability": "gaia.flood.read@v1",
        "lat": 52.5,
        "lon": -1.5,
        "place": "Environment Agency flood warnings (OGL — England only, not SEPA/NRW)",
        "kind": "event",
        "mode": "live",
    },
    "usgs-rtfi-01": {
        "layer": "flood",
        "label": "USGS Flood Impact Thresholds",
        "capability": "gaia.flood.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "USGS RT-FI surveyed locations with provisional threshold exceedances",
        "kind": "event",
        "mode": "live",
    },
    "ptwc-01": {
        "layer": "tsunami",
        "label": "PTWC Tsunami Alerts",
        "capability": "gaia.tsunami.read@v1",
        "lat": 21.3069,
        "lon": -157.8583,
        "place": "PTWC Atom warning product (U.S. PD — not a tide gauge; empty ≠ all-clear)",
        "kind": "event",
        "mode": "live",
    },
    "kystverket-ais-01": {
        "layer": "ais",
        "label": "Kystverket AIS",
        "capability": "gaia.ais.public.read@v1",
        "lat": 60.3913,
        "lon": 5.3221,
        "place": "Norwegian waters AIS via BarentsWatch (NLOD 2.0 — not Fintraffic, not own-edge)",
        "kind": "event",
        "mode": "live",
    },
    "adsb-lol-01": {
        "layer": "adsb",
        "label": "ADSB.lol (LHR)",
        "capability": "gaia.adsb.public.read@v1",
        "lat": 51.4700,
        "lon": -0.4543,
        "place": "adsb.lol ODbL 1.0 area query — not own-edge dump1090, not OpenSky/ADSBx",
        "kind": "event",
        "mode": "live",
    },
    "hms-smoke-01": {
        "layer": "smoke",
        "label": "NOAA HMS Smoke",
        "capability": "gaia.smoke.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "North America qualitative smoke polygons (U.S. PD; not PM2.5)",
        "kind": "event",
        "mode": "live",
    },
    "usgs-wq-01": {
        "layer": "water_quality",
        "label": "USGS Continuous Water Quality Network",
        "capability": "gaia.water_quality.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "All current USGS stations in the requested bbox (provisional)",
        "kind": "event",
        "mode": "live",
    },
    "usgs-groundwater-01": {
        "layer": "groundwater",
        "label": "USGS Groundwater Wells",
        "capability": "gaia.groundwater.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Pilot wells in Maine, New York and Kentucky",
        "kind": "event",
        "mode": "live",
    },
    "hubeau-groundwater-01": {
        "layer": "groundwater",
        "label": "Hub'Eau Groundwater Wells",
        "capability": "gaia.groundwater.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Eight pilot wells in mainland France",
        "kind": "event",
        "mode": "live",
    },
    "imerg-01": {
        "layer": "precipitation",
        "label": "NASA GPM IMERG",
        "capability": "gaia.precipitation.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "Half-hour Early Run grid samples (Earthdata token; preliminary)",
        "kind": "event",
        "mode": "live",
    },
    "nexrad-status-01": {
        "layer": "radar",
        "label": "NEXRAD WSR-88D Status",
        "capability": "gaia.radar.status.read@v1",
        "lat": 0.0,
        "lon": 0.0,
        "place": "One operational reading per WSR-88D coordinate (not reflectivity pixels)",
        "kind": "event",
        "mode": "live",
    },
    "nsidc-ice-01": {
        "layer": "sea_ice", "label": "NOAA/NSIDC Sea Ice Index",
        "capability": "gaia.sea_ice.read@v1", "lat": 90.0, "lon": 0.0,
        "place": "Daily 25-km Arctic concentration cells (v4; not for navigation)",
        "kind": "event", "mode": "live",
    },
    # ── P5 (licence-pinned public relays) ──────────────────────────────────
    # Point meshes: each pin is a real coordinate you click for a local reading
    # (same UX as weather/river pins). Cluster parents (road/rail/drought/…) fan
    # out to viewport map_points via hotspots[].
    **{
        device_id: {
            "layer": "river",
            "label": f"PEGELONLINE {station}",
            "capability": "gaia.river.read@v1",
            "lat": lat,
            "lon": lon,
            "place": f"{place} (WSV PEGELONLINE · DL-DE-Zero-2.0)",
            "kind": "point",
            "mode": "live",
        }
        for device_id, station, lat, lon, place in (
            ("pegel-bonn-01", "BONN", 50.7364, 7.1080, "Rhine at Bonn"),
            ("pegel-koeln-01", "KÖLN", 50.9369, 6.9633, "Rhine at Köln"),
            ("pegel-koblenz-01", "KOBLENZ", 50.3586, 7.6047, "Rhine at Koblenz"),
            ("pegel-mainz-01", "MAINZ", 50.0040, 8.2753, "Rhine at Mainz"),
            ("pegel-mannheim-01", "MANNHEIM", 49.4839, 8.4552, "Rhine at Mannheim"),
            ("pegel-worms-01", "WORMS", 49.6318, 8.3775, "Rhine at Worms"),
            ("pegel-speyer-01", "SPEYER", 49.3238, 8.4487, "Rhine at Speyer"),
            ("pegel-maxau-01", "MAXAU", 49.0390, 8.3056, "Rhine at Maxau"),
            ("pegel-kehl-01", "KEHL-KRONENHOF", 48.5633, 7.8077, "Rhine at Kehl"),
            ("pegel-breisach-01", "BREISACH", 48.0432, 7.5726, "Rhine at Breisach"),
            ("pegel-dresden-01", "DRESDEN", 51.0545, 13.7388, "Elbe at Dresden"),
            ("pegel-pirna-01", "PIRNA", 50.9646, 13.9298, "Elbe at Pirna"),
            ("pegel-schoena-01", "SCHÖNA", 50.8758, 14.2352, "Elbe at Schöna"),
            ("pegel-frankfurt-main-01", "FRANKFURT OSTHAFEN", 50.1057, 8.7150, "Main at Frankfurt"),
            ("pegel-raunheim-01", "RAUNHEIM", 50.0162, 8.4483, "Main at Raunheim"),
            ("pegel-koblenz-mosel-01", "Koblenz OP", 50.3679, 7.5807, "Mosel at Koblenz"),
            ("pegel-mannheim-neckar-01", "Mannheim Neckar", 49.4944, 8.4694, "Neckar at Mannheim"),
            ("pegel-hannmuenden-01", "HANN.MUENDEN", 51.4258, 9.6409, "Weser at Hann. Münden"),
            ("pegel-bremen-weser-01", "GROSSE WESERBRÜCKE", 53.0731, 8.8036, "Weser at Bremen"),
            ("pegel-frankfurt-oder-01", "FRANKFURT1 (ODER)", 52.3578, 14.5517, "Oder at Frankfurt"),
            ("pegel-eisenhuettenstadt-01", "EISENHÜTTENSTADT", 52.1532, 14.6879, "Oder at Eisenhüttenstadt"),
            ("pegel-calbe-01", "CALBE UP", 51.9063, 11.7888, "Saale at Calbe"),
        )
    },
    **{
        device_id: {
            "layer": "aviation",
            "label": f"METAR {icao}",
            "capability": "gaia.aviation.read@v1",
            "lat": lat,
            "lon": lon,
            "place": f"{place} METAR (AviationWeather · U.S. PD)",
            "kind": "point",
            "mode": "live",
        }
        for device_id, icao, lat, lon, place in (
            ("metar-kjfk-01", "KJFK", 40.6398, -73.7789, "JFK Airport"),
            ("metar-klga-01", "KLGA", 40.7772, -73.8726, "LaGuardia Airport"),
            ("metar-kbos-01", "KBOS", 42.3656, -71.0096, "Boston Logan"),
            ("metar-kord-01", "KORD", 41.9742, -87.9073, "Chicago O'Hare"),
            ("metar-klax-01", "KLAX", 33.9425, -118.4081, "Los Angeles Intl"),
            ("metar-ksfo-01", "KSFO", 37.6213, -122.3790, "San Francisco Intl"),
            ("metar-egll-01", "EGLL", 51.4700, -0.4543, "London Heathrow"),
            ("metar-lfpg-01", "LFPG", 49.0097, 2.5479, "Paris CDG"),
            ("metar-eddf-01", "EDDF", 50.0379, 8.5622, "Frankfurt Main"),
            ("metar-eddk-01", "EDDK", 50.8659, 7.1427, "Cologne/Bonn"),
            ("metar-eham-01", "EHAM", 52.3105, 4.7683, "Amsterdam Schiphol"),
            ("metar-efhk-01", "EFHK", 60.3172, 24.9633, "Helsinki Vantaa"),
            ("metar-rjtt-01", "RJTT", 35.5494, 139.7798, "Tokyo Haneda"),
            ("metar-yssy-01", "YSSY", -33.9399, 151.1753, "Sydney Kingsford Smith"),
        )
    },
    "fintraffic-road-01": {
        "layer": "road",
        "label": "Fintraffic Road Weather",
        "capability": "gaia.road.read@v1",
        "lat": 60.1699,
        "lon": 24.9384,
        "place": "Finnish road weather stations (CC BY 4.0 — credit Fintraffic)",
        "kind": "event",
        "mode": "live",
    },
    "trafikverket-road-01": {
        "layer": "road",
        "label": "Trafikverket Road Weather",
        "capability": "gaia.road.read@v1",
        "lat": 59.3293,
        "lon": 18.0686,
        "place": "Swedish road weather stations (Trafikverket · CC0)",
        "kind": "event",
        "mode": "live",
    },
    "autobahn-road-warnings-01": {
        "layer": "road_events",
        "label": "German Autobahn Warnings",
        "capability": "gaia.road.events.read@v1",
        "lat": 50.1109,
        "lon": 8.6821,
        "place": "BASt Autobahn congestion/incident notices (GeoNutzV §2; warning ≠ gauge)",
        "kind": "event",
        "mode": "live",
        "max_ttl_s": 300,
    },
    "fintraffic-rail-01": {
        "layer": "rail",
        "label": "Fintraffic Rail",
        "capability": "gaia.rail.read@v1",
        "lat": 60.1699,
        "lon": 24.9384,
        "place": "Finnish train locations (CC BY 4.0 — credit Fintraffic)",
        "kind": "event",
        "mode": "live",
    },
    "fintraffic-road-announcements-01": {
        "layer": "road_events", "label": "Fintraffic Traffic Announcements",
        "capability": "gaia.road.events.read@v1", "lat": 0.0, "lon": 0.0,
        "place": "Finnish traffic announcements", "kind": "event", "mode": "live",
    },
    "fintraffic-roadworks-01": {
        "layer": "road_events", "label": "Fintraffic Roadworks",
        "capability": "gaia.road.events.read@v1", "lat": 0.0, "lon": 0.0,
        "place": "Finnish roadwork notices", "kind": "event", "mode": "live",
    },
    "ndw-road-srti-01": {
        "layer": "road_events", "label": "NDW Dutch Road Incidents",
        "capability": "gaia.road.events.read@v1", "lat": 0.0, "lon": 0.0,
        "place": "Netherlands", "kind": "event", "mode": "live", "max_ttl_s": 120,
    },
    "ndw-road-closures-01": {
        "layer": "road_events", "label": "NDW Dutch Road Closures",
        "capability": "gaia.road.events.read@v1", "lat": 0.0, "lon": 0.0,
        "place": "Netherlands", "kind": "event", "mode": "live", "max_ttl_s": 120,
    },
    "awc-gairmet-01": {
        "layer": "aviation_hazards", "label": "NOAA G-AIRMET",
        "capability": "gaia.aviation.hazards.read@v1", "lat": 0.0, "lon": 0.0,
        "place": "NOAA/NWS CONUS aviation forecast advisory snapshots", "kind": "event", "mode": "live",
    },
    "usdm-01": {
        "layer": "drought",
        "label": "U.S. Drought Monitor",
        "capability": "gaia.drought.read@v1",
        "lat": 39.8283,
        "lon": -98.5795,
        "place": "USDM weekly state statistics (attribute NDMC / USDA / NOAA / NASA)",
        "kind": "event",
        "mode": "live",
    },
    "geoshake-01": {
        "layer": "quake",
        "label": "GeoShake Earthquakes",
        "capability": "gaia.quake.read@v1",
        "lat": 37.0,
        "lon": -120.0,
        "place": "GeoShake community catalog (CC BY 4.0 — not a USGS replacement)",
        "kind": "event",
        "mode": "live",
    },
    "naad-01": {
        "layer": "alerts",
        "label": "Canada NAAD Alerts",
        "capability": "gaia.alerts.read@v1",
        "lat": 56.1304,
        "lon": -106.3468,
        "place": "NAAD / Alert Ready Atom CAP-CP (Canada only — cite issuing authority)",
        "kind": "event",
        "mode": "live",
    },
    "swpc-solarwind-01": {
        "layer": "spacewx",
        "label": "SWPC Solar Wind",
        "capability": "gaia.spacewx.read@v1",
        "lat": 40.015,
        "lon": -105.270,
        "place": "NOAA SWPC real-time solar wind (U.S. PD · Boulder pin)",
        "kind": "event",
        "mode": "live",
    },
    "swpc-xray-01": {
        "layer": "spacewx",
        "label": "SWPC GOES X-ray",
        "capability": "gaia.spacewx.read@v1",
        "lat": 40.015,
        "lon": -105.270,
        "place": "NOAA SWPC GOES primary X-ray flux (U.S. PD · Boulder pin)",
        "kind": "event",
        "mode": "live",
    },
    "donki-01": {
        "layer": "spacewx",
        "label": "NASA DONKI",
        "capability": "gaia.spacewx.read@v1",
        "lat": 40.015,
        "lon": -105.270,
        "place": "NASA DONKI notifications (open data — cite NASA/CCMC; Boulder pin)",
        "kind": "event",
        "mode": "live",
    },
    # ── P6 cluster parents ────────────────────────────────────────────────
    "epa-uv-01": {
        "layer": "uv",
        "label": "EPA UV Forecast",
        "capability": "gaia.uv.read@v1",
        "lat": 39.8283,
        "lon": -98.5795,
        "place": "U.S. city ZIP forecast cluster (EPA Envirofacts; not in-situ)",
        "kind": "event",
        "mode": "live",
    },
    "met-ie-01": {
        "layer": "weather",
        "label": "Met Éireann Observations",
        "capability": "gaia.weather.read@v1",
        "lat": 53.428,
        "lon": -6.241,
        "place": "Irish synoptic station cluster (Met Éireann · CC BY 4.0)",
        "kind": "event",
        "mode": "live",
    },
    "frost-blindern-01": {
        "layer": "weather",
        "label": "Frost · Blindern",
        "capability": "gaia.weather.read@v1",
        "lat": 59.9423,
        "lon": 10.72,
        "place": "Oslo Blindern (MET Norway Frost · CC BY 4.0 + NLOD; not METAR)",
        "kind": "point",
        "mode": "live",
    },
    "frost-bergen-01": {
        "layer": "weather",
        "label": "Frost · Bergen",
        "capability": "gaia.weather.read@v1",
        "lat": 60.383,
        "lon": 5.332,
        "place": "Bergen Florida (MET Norway Frost · CC BY 4.0 + NLOD; not METAR)",
        "kind": "point",
        "mode": "live",
    },
    "dmi-cph-01": {
        "layer": "weather",
        "label": "DMI · Copenhagen",
        "capability": "gaia.weather.read@v1",
        "lat": 55.614,
        "lon": 12.6454,
        "place": "Copenhagen / Kastrup (DMI metObs · CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    "dmi-odense-01": {
        "layer": "weather",
        "label": "DMI · Odense",
        "capability": "gaia.weather.read@v1",
        "lat": 55.4749,
        "lon": 10.3305,
        "place": "Odense / Funen (DMI metObs · CC BY 4.0)",
        "kind": "point",
        "mode": "live",
    },
    # ── SIM (physics simulators — always present on GAIA; no upstream source) ─
    "ws-01": {
        "layer": "weather",
        "label": "Weather Sim A",
        "capability": "gaia.weather.read@v1",
        "lat": _DEMO_LAT,
        "lon": _DEMO_LON,
        "place": "GAIA demo campus (sim)",
        "kind": "point",
        "mode": "sim",
    },
    "ws-02": {
        "layer": "weather",
        "label": "Weather Sim B",
        "capability": "gaia.weather.read@v1",
        "lat": _DEMO_LAT + 0.012,
        "lon": _DEMO_LON + 0.018,
        "place": "GAIA demo campus (sim)",
        "kind": "point",
        "mode": "sim",
    },
    "aq-01": {
        "layer": "air",
        "label": "Air Quality Sim",
        "capability": "gaia.air.read@v1",
        "lat": _DEMO_LAT - 0.008,
        "lon": _DEMO_LON + 0.022,
        "place": "GAIA demo campus (sim)",
        "kind": "point",
        "mode": "sim",
    },
    "em-01": {
        "layer": "energy",
        "label": "Energy Meter Sim",
        "capability": "gaia.energy.read@v1",
        "lat": _DEMO_LAT + 0.006,
        "lon": _DEMO_LON - 0.015,
        "place": "GAIA demo campus (sim)",
        "kind": "point",
        "mode": "sim",
    },
}

# Global Open-Meteo mesh (Ottawa, New Delhi, Tokyo, …) — keep in sync with GAIA.
STATION_CATALOG.update(atlas_catalog_entries())
# Sensor.Community mesh (Stuttgart, Munich, …) — map anchors; lat/lon also on SKU.
STATION_CATALOG.update(sc_mesh_catalog_entries())
# Operator one-command extras (gaia/config/extra_sensors.yaml mirror).
STATION_CATALOG.update(extra_sensor_entries())

# P6 / P7 / P9 point meshes.
for _did, _code, _lat, _lon, _place, _source in (
    ("ea-kingston-01", "Kingston", 51.415482, -0.307629, "Thames at Kingston", "EA Hydrology · OGL v3"),
    ("ea-reading-01", "Reading", 51.461010, -0.967862, "Thames at Reading", "EA Hydrology · OGL v3"),
    ("ea-bewdley-01", "Bewdley", 52.383072, -2.321186, "Severn at Bewdley", "EA Hydrology · OGL v3"),
    ("ea-northmuskham-01", "North Muskham", 53.136170, -0.799124, "Trent at North Muskham", "EA Hydrology · OGL v3"),
    ("ea-armley-01", "Armley", 53.801967, -1.575189, "Aire at Armley", "EA Hydrology · OGL v3"),
    ("ea-bywell-01", "Bywell", 54.949776, -1.940430, "Tyne at Bywell", "EA Hydrology · OGL v3"),
    ("ea-skelton-01", "Skelton", 53.991268, -1.134472, "Ouse at Skelton", "EA Hydrology · OGL v3"),
    ("ea-windsor-01", "Windsor", 51.485663, -0.589344, "Thames at Windsor", "EA Hydrology · OGL v3"),
    ("ea-maidenhead-01", "Maidenhead", 51.52419, -0.70203, "Thames at Maidenhead", "EA Hydrology · OGL v3"),
    ("ea-walton-01", "Walton", 51.3919, -0.421389, "Thames at Walton", "EA Hydrology · OGL v3"),
    ("ea-oxford-01", "Oxford", 51.750607, -1.246653, "Cherwell at Oxford", "EA Hydrology · OGL v3"),
    ("ea-colwick-01", "Colwick", 52.953477, -1.078373, "Trent at Colwick", "EA Hydrology · OGL v3"),
    ("ea-evesham-01", "Evesham", 52.091994, -1.94292, "Avon at Evesham", "EA Hydrology · OGL v3"),
    ("ea-bathford-01", "Bathford", 51.401758, -2.310019, "Avon at Bathford", "EA Hydrology · OGL v3"),
    ("ea-thorverton-01", "Thorverton", 50.804172, -3.511302, "Exe at Thorverton", "EA Hydrology · OGL v3"),
    ("ea-lowmoor-01", "Low Moor", 54.488963, -1.438958, "Tees at Low Moor", "EA Hydrology · OGL v3"),
    ("ea-methley-01", "Methley", 53.726053, -1.382684, "Calder at Methley", "EA Hydrology · OGL v3"),
    ("ea-derby-01", "Derby", 52.928202, -1.47491, "Derwent at Derby", "EA Hydrology · OGL v3"),
    ("ea-manchester-01", "Manchester", 53.499886, -2.271622, "Irwell at Manchester", "EA Hydrology · OGL v3"),
    ("ea-adwick-01", "Adwick", 53.512713, -1.282505, "Dearne at Adwick", "EA Hydrology · OGL v3"),
    ("rws-lobith-01", "Lobith", 51.8495, 6.1024, "Boven-Rijn at Lobith", "Rijkswaterstaat · CC0"),
    ("rws-tiel-01", "Tiel", 51.882384, 5.440687, "Waal at Tiel", "Rijkswaterstaat · CC0"),
    ("rws-nijmegen-01", "Nijmegen", 51.853, 5.854, "Waal at Nijmegen", "Rijkswaterstaat · CC0"),
    ("rws-kampen-01", "Kampen", 52.552, 5.9264, "IJssel at Kampen", "Rijkswaterstaat · CC0"),
    ("rws-zutphen-01", "Zutphen", 52.154, 6.182, "IJssel at Zutphen", "Rijkswaterstaat · CC0"),
    ("sepa-abington-01", "Abington", 55.48691533, -3.69056827, "Clyde at Abington", "SEPA KiWIS · OGL"),
    ("sepa-almondbank-01", "Almondbank", 56.41527516, -3.51359839, "Almond at Almondbank", "SEPA KiWIS · OGL"),
    ("sepa-aberlour-01", "Aberlour", 57.48021805, -3.205975095, "Spey at Aberlour", "SEPA KiWIS · OGL"),
    ("sepa-ancrum-01", "Ancrum", 55.51244139, -2.580776051, "Ale Water at Ancrum", "SEPA KiWIS · OGL"),
    ("sepa-alford-01", "Alford", 57.24230294, -2.717123004, "Don at Alford", "SEPA KiWIS · OGL"),
    ("nrw-4016-01", "NRW 4016", 51.4816, -3.1791, "Cardiff area gauge 4016", "NRW River Levels · OGL"),
    ("nrw-4060-01", "NRW 4060", 51.747, -3.379, "South Wales gauge 4060", "NRW River Levels · OGL"),
    ("nrw-4164-01", "NRW 4164", 53.140, -3.280, "North Wales gauge 4164", "NRW River Levels · OGL"),
    # P9 Hub'Eau FR
    ("hubeau-paris-01", "Paris Austerlitz", 48.8447, 2.3655, "Seine at Paris Austerlitz", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-orleans-01", "Orléans", 47.8980, 1.9045, "Loire at Orléans", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-lyon-rhone-01", "Lyon Rhône", 45.7683, 4.8384, "Rhône at Lyon Pont Morand", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-toulouse-01", "Toulouse", 43.5980, 1.4400, "Garonne at Toulouse", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-bordeaux-01", "Bordeaux", 44.8600, -0.5527, "Garonne at Bordeaux", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-strasbourg-01", "Strasbourg", 48.5925, 7.8029, "Rhine at Strasbourg", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-verdun-01", "Verdun", 49.1621, 5.3867, "Meuse at Verdun", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-grenoble-01", "Grenoble", 45.1930, 5.7250, "Isère at Grenoble", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-meuse-sm-01", "Saint-Mihiel", 48.8710, 5.5306, "Meuse at Saint-Mihiel", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-dore-01", "Dore K322", 45.7663, 2.8305, "Dore basin gauge K322", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-tarn-01", "Tarn O303", 44.3459, 3.6205, "Tarn headwaters O303", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-rhone-v352-01", "Rhône V352", 45.2060, 4.7866, "Rhône tributary V352", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-rhone-v501-01", "Rhône V501", 44.5426, 4.4098, "Rhône mid V501", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-rhone-v504-01", "Rhône V504", 44.4064, 4.2161, "Rhône mid V504", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-correze-01", "Corrèze P392", 45.1641, 1.5406, "Corrèze basin P392", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-bretagne-01", "Brittany J132", 48.4903, -2.6061, "Brittany gauge J132", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-seine-f466-01", "Seine F466", 48.7012, 2.2340, "Seine upstream F466", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-seine-f490-01", "Seine F490", 48.7802, 2.4183, "Seine F490", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-saone-lyon-01", "Saône Lyon", 45.7661, 4.8305, "Saône at Lyon", "Hub'Eau · Etalab OL 2.0"),
    ("hubeau-rouen-01", "Rouen", 49.4433, 1.0720, "Seine at Rouen", "Hub'Eau · Etalab OL 2.0"),
    # P9 eHYD AT
    ("ehyd-achleiten-01", "Achleiten", 48.5827, 13.5033, "Donau at Achleiten", "eHYD · CC BY 4.0"),
    ("ehyd-thebner-01", "Thebnerstraßl", 48.1665, 16.9837, "Donau at Thebnerstraßl", "eHYD · CC BY 4.0"),
    ("ehyd-wildungs-01", "Wildungsmauer", 48.1148, 16.8043, "Donau at Wildungsmauer", "eHYD · CC BY 4.0"),
    ("ehyd-kienstock-01", "Kienstock", 48.3823, 15.4626, "Donau at Kienstock", "eHYD · CC BY 4.0"),
    ("ehyd-kirchbichl-01", "Kirchbichl", 47.5228, 12.0933, "Inn at Kirchbichl", "eHYD · CC BY 4.0"),
    ("ehyd-brixlegg-01", "Brixlegg", 47.4326, 11.8729, "Inn at Brixlegg", "eHYD · CC BY 4.0"),
    ("ehyd-jenbach-01", "Jenbach", 47.3889, 11.7892, "Inn at Jenbach-Rotholz", "eHYD · CC BY 4.0"),
    ("ehyd-oberndorf-01", "Oberndorf", 47.9396, 12.9267, "Salzach at Oberndorf", "eHYD · CC BY 4.0"),
    ("ehyd-salzburg-01", "Salzburg", 47.7984, 13.0544, "Salzach at Salzburg-Nonntal", "eHYD · CC BY 4.0"),
    ("ehyd-golling-01", "Golling", 47.5958, 13.1634, "Salzach at Golling", "eHYD · CC BY 4.0"),
    ("ehyd-bruck-mur-01", "Bruck Mur", 47.4100, 15.2814, "Mur at Bruck", "eHYD · CC BY 4.0"),
    ("ehyd-graz-01", "Graz", 47.0783, 15.4329, "Mur at Graz", "eHYD · CC BY 4.0"),
    ("ehyd-mureck-01", "Mureck", 46.7114, 15.7922, "Mur at Mureck", "eHYD · CC BY 4.0"),
    ("ehyd-lavamuend-01", "Lavamünd", 46.6166, 14.9749, "Drau at Lavamünd Grenze", "eHYD · CC BY 4.0"),
    ("ehyd-amlach-01", "Amlach", 46.7740, 13.5232, "Drau at Amlach", "eHYD · CC BY 4.0"),
    ("ehyd-steyr-01", "Steyr", 48.0433, 14.4249, "Enns at Steyr", "eHYD · CC BY 4.0"),
    ("ehyd-admont-01", "Admont", 47.5812, 14.4617, "Enns at Admont", "eHYD · CC BY 4.0"),
    ("ehyd-badischl-01", "Bad Ischl", 47.7102, 13.6283, "Traun at Bad Ischl", "eHYD · CC BY 4.0"),
    ("ehyd-bangs-01", "Bangs", 47.2737, 9.5348, "Rhein at Bangs", "eHYD · CC BY 4.0"),
    ("ehyd-lustenau-01", "Lustenau", 47.4516, 9.6627, "Rhein at Lustenau", "eHYD · CC BY 4.0"),
    ("ehyd-hohenau-01", "Hohenau", 48.6005, 16.9331, "March at Hohenau", "eHYD · CC BY 4.0"),
    ("ehyd-angern-01", "Angern", 48.3831, 16.8338, "March at Angern", "eHYD · CC BY 4.0"),
    ("ehyd-deutschhaslau-01", "Deutsch Haslau", 48.0476, 16.9431, "Leitha at Deutsch Haslau", "eHYD · CC BY 4.0"),
    ("ehyd-kajetans-01", "Kajetansbrücke", 46.9520, 10.5116, "Inn at Kajetansbrücke", "eHYD · CC BY 4.0"),
):
    STATION_CATALOG[_did] = {
        "layer": "river", "label": _code, "capability": "gaia.river.read@v1",
        "lat": _lat, "lon": _lon, "place": f"{_place} ({_source})",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place, _source in (
    ("smhi-wx-arlanda-01", "Arlanda", 59.6519, 17.9186, "Stockholm-Arlanda", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-stockholm-01", "Stockholm", 59.3537, 18.0635, "Stockholm Observatoriekullen", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-goteborg-01", "Göteborg", 57.7156, 11.9924, "Göteborg A", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-malmo-01", "Malmö", 55.5729, 13.0729, "Malmö A", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-uppsala-01", "Uppsala", 59.9000, 17.5914, "Uppsala Aut", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-umea-01", "Umeå", 63.7947, 20.2900, "Umeå Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-lulea-01", "Luleå", 65.5430, 22.1219, "Luleå Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-orebro-01", "Örebro", 59.2289, 15.0455, "Örebro Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-linkoping-01", "Linköping", 58.4061, 15.5264, "Linköping Malmslätt", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-karlstad-01", "Karlstad", 59.4447, 13.3375, "Karlstad Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-visby-01", "Visby", 57.6678, 18.3516, "Visby Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-kiruna-01", "Kiruna", 67.8219, 20.3369, "Kiruna Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-sundsvall-01", "Sundsvall", 62.5303, 17.4422, "Sundsvall-Timrå", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-kalmar-01", "Kalmar", 56.6853, 16.2875, "Kalmar Flygplats", "SMHI MetObs · CC BY 4.0"),
    ("smhi-wx-abisko-01", "Abisko", 68.3538, 18.8164, "Abisko Aut", "SMHI MetObs · CC BY 4.0"),
    ("frost-trondheim-01", "Trondheim", 63.4206, 10.4078, "Trondheim Voll", "MET Norway Frost · CC BY 4.0 + NLOD"),
    ("frost-tromso-01", "Tromsø", 69.6536, 18.9368, "Tromsø", "MET Norway Frost · CC BY 4.0 + NLOD"),
    ("frost-stavanger-01", "Stavanger", 58.8767, 5.6378, "Stavanger", "MET Norway Frost · CC BY 4.0 + NLOD"),
    ("frost-kristiansand-01", "Kristiansand", 58.2043, 8.0850, "Kristiansand", "MET Norway Frost · CC BY 4.0 + NLOD"),
    ("dmi-aarhus-01", "Aarhus", 56.297, 10.619, "Aarhus area", "DMI metObs · CC BY 4.0"),
    ("dmi-aalborg-01", "Aalborg", 57.095, 9.856, "Aalborg", "DMI metObs · CC BY 4.0"),
    ("dmi-billund-01", "Billund", 55.740, 9.152, "Billund", "DMI metObs · CC BY 4.0"),
    ("fmi-tampere-01", "Tampere", 61.4978, 23.7610, "Tampere", "FMI · CC BY 4.0"),
    ("fmi-turku-01", "Turku", 60.4518, 22.2666, "Turku", "FMI · CC BY 4.0"),
    ("fmi-oulu-01", "Oulu", 65.0121, 25.4651, "Oulu", "FMI · CC BY 4.0"),
    ("fmi-rovaniemi-01", "Rovaniemi", 66.5039, 25.7294, "Rovaniemi", "FMI · CC BY 4.0"),
    # P10 Singapore NEA weather
    ("sg-wx-eastcoast-01", "S107", 1.3133, 103.9620, "East Coast Parkway", "Singapore NEA · Open Data Licence"),
    ("sg-wx-marina-01", "S108", 1.2799, 103.8703, "Marina Gardens Drive", "Singapore NEA · Open Data Licence"),
    ("sg-wx-nanyang-01", "S44", 1.3458, 103.6817, "Nanyang Avenue", "Singapore NEA · Open Data Licence"),
    ("sg-wx-choachukang-01", "S121", 1.3738, 103.7217, "Old Choa Chu Kang Road", "Singapore NEA · Open Data Licence"),
    ("sg-wx-payalebar-01", "S06", 1.3570, 103.9040, "Paya Lebar Airport", "Singapore NEA · Open Data Licence"),
    ("sg-wx-ubin-01", "S106", 1.4168, 103.9673, "Pulau Ubin", "Singapore NEA · Open Data Licence"),
    ("sg-wx-scotts-01", "S111", 1.3106, 103.8365, "Scotts Road", "Singapore NEA · Open Data Licence"),
    ("sg-wx-sentosa-01", "S60", 1.2504, 103.8275, "Sentosa", "Singapore NEA · Open Data Licence"),
    ("sg-wx-tuas-01", "S115", 1.2938, 103.6184, "Tuas South Avenue 3", "Singapore NEA · Open Data Licence"),
    ("sg-wx-westcoast-01", "S116", 1.2824, 103.7545, "West Coast Highway", "Singapore NEA · Open Data Licence"),
    ("sg-wx-semakau-01", "S102", 1.1902, 103.7657, "Semakau Island", "Singapore NEA · Open Data Licence"),
    ("sg-wx-s23-01", "S23", 1.3858, 103.7119, "NW Singapore S23", "Singapore NEA · Open Data Licence"),
    # P10 HKO
    ("hko-wx-observatory-01", "HKO", 22.3022, 114.1743, "Hong Kong Observatory", "HKO · DATA.GOV.HK"),
    ("hko-wx-kingspark-01", "King's Park", 22.3119, 114.1728, "King's Park", "HKO · DATA.GOV.HK"),
    ("hko-wx-wongchukhang-01", "Wong Chuk Hang", 22.2478, 114.1736, "Wong Chuk Hang", "HKO · DATA.GOV.HK"),
    ("hko-wx-takwuling-01", "Ta Kwu Ling", 22.5286, 114.1567, "Ta Kwu Ling", "HKO · DATA.GOV.HK"),
    ("hko-wx-laufaushan-01", "Lau Fau Shan", 22.4683, 113.9836, "Lau Fau Shan", "HKO · DATA.GOV.HK"),
    ("hko-wx-taipo-01", "Tai Po", 22.4500, 114.1689, "Tai Po", "HKO · DATA.GOV.HK"),
    ("hko-wx-shatin-01", "Sha Tin", 22.3833, 114.1889, "Sha Tin", "HKO · DATA.GOV.HK"),
    ("hko-wx-tuenmun-01", "Tuen Mun", 22.3911, 113.9772, "Tuen Mun", "HKO · DATA.GOV.HK"),
    ("hko-wx-tseungkwano-01", "Tseung Kwan O", 22.3075, 114.2522, "Tseung Kwan O", "HKO · DATA.GOV.HK"),
    ("hko-wx-saikung-01", "Sai Kung", 22.3833, 114.2700, "Sai Kung", "HKO · DATA.GOV.HK"),
    ("hko-wx-cheungchau-01", "Cheung Chau", 22.2081, 114.0286, "Cheung Chau", "HKO · DATA.GOV.HK"),
    ("hko-wx-cheklapkok-01", "Chek Lap Kok", 22.3089, 113.9147, "Chek Lap Kok", "HKO · DATA.GOV.HK"),
    ("hko-wx-tsingyi-01", "Tsing Yi", 22.3456, 114.1069, "Tsing Yi", "HKO · DATA.GOV.HK"),
    ("hko-wx-happyvalley-01", "Happy Valley", 22.2700, 114.1836, "Happy Valley", "HKO · DATA.GOV.HK"),
    ("hko-wx-stanley-01", "Stanley", 22.2186, 114.2136, "Stanley", "HKO · DATA.GOV.HK"),
):
    STATION_CATALOG[_did] = {
        "layer": "weather", "label": _code, "capability": "gaia.weather.read@v1",
        "lat": _lat, "lon": _lon, "place": f"{_place} ({_source})",
        "kind": "point", "mode": "live",
    }

for _did, _region, _lat, _lon, _place in (
    ("sg-psi-central-01", "central", 1.35735, 103.8200, "Singapore Central"),
    ("sg-psi-north-01", "north", 1.41803, 103.8200, "Singapore North"),
    ("sg-psi-south-01", "south", 1.29587, 103.8200, "Singapore South"),
    ("sg-psi-east-01", "east", 1.35735, 103.9400, "Singapore East"),
    ("sg-psi-west-01", "west", 1.35735, 103.7000, "Singapore West"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"SG PSI {_region}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Singapore NEA PSI · Open Data Licence)",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("be-aq-brussels-01", "100034", 50.8436, 4.3670, "Brussels Régent"),
    ("be-aq-mechelen-01", "100022", 51.0204, 4.4833, "Mechelen"),
    ("be-aq-deurne-01", "100040", 51.2264, 4.4487, "Antwerp Deurne"),
    ("be-aq-liege-01", "100030", 50.6380, 5.5718, "Liège"),
    ("be-aq-roeselare-01", "100005", 50.9532, 3.1212, "Roeselare"),
    ("be-aq-zelzate-01", "100012", 51.1961, 3.8229, "Zelzate"),
    ("be-aq-aarschot-01", "100014", 50.9775, 4.8376, "Aarschot"),
    ("be-aq-boom-01", "100011", 51.0920, 4.3801, "Boom"),
    ("be-aq-charleroi-01", "100044", 50.4516, 4.4255, "Charleroi Airport"),
    ("be-aq-linkeroever-01", "100008", 51.2362, 4.3852, "Antwerp Linkeroever"),
    ("be-aq-dessel-01", "100018", 51.2337, 5.1640, "Dessel"),
    ("be-aq-vilvoorde-01", "100016", 50.9414, 4.4367, "Vilvoorde"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"IRCELINE {_code}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (IRCELINE · CC BY 4.0)",
        "kind": "point", "mode": "live",
    }

# GIOŚ Poland PM2.5 (CC BY 4.0 — Źródło danych: GIOŚ - EKOINFONET)
for _did, _station, _lat, _lon, _place in (
    ("pl-aq-warsaw-01", "530", 52.219298, 21.004724, "Warszawa, Al. Niepodległości"),
    ("pl-aq-krakow-01", "400", 50.057678, 19.926189, "Kraków, Aleja Krasińskiego"),
    ("pl-aq-wroclaw-01", "117", 51.129378, 17.02925, "Wrocław, wyb. Conrada-Korzeniowskiego"),
    ("pl-aq-poznan-01", "944", 52.420319, 16.877289, "Poznań, ul. Dąbrowskiego"),
    ("pl-aq-gdansk-01", "729", 54.353196, 18.635267, "Gdańsk, ul. Powstańców Warszawskich"),
    ("pl-aq-lodz-01", "295", 51.75805, 19.529786, "Łódź, ul. Czernika"),
    ("pl-aq-katowice-01", "814", 50.264611, 18.975028, "Katowice, ul. Kossutha"),
    ("pl-aq-lublin-01", "266", 51.259431, 22.569133, "Lublin, ul. Obywatelska"),
    ("pl-aq-bialystok-01", "11174", 53.144122, 23.216322, "Białystok, ul. 42 Pułku Piechoty"),
    ("pl-aq-szczecin-01", "987", 53.432169, 14.5539, "Szczecin, ul. Piłsudskiego"),
    ("pl-aq-bydgoszcz-01", "156", 53.121764, 17.987906, "Bydgoszcz, Pl. Poznański"),
    ("pl-aq-gdynia-01", "732", 54.560836, 18.493331, "Gdynia, ul. Porębskiego"),
    ("pl-aq-czestochowa-01", "798", 50.817217, 19.118997, "Częstochowa, Al. AK/Jana Pawła II"),
    ("pl-aq-radom-01", "515", 51.399084, 21.147474, "Radom, ul. Tochtermana"),
    ("pl-aq-torun-01", "208", 53.017628, 18.612808, "Toruń, ul. Przy Kaszowniku"),
    ("pl-aq-kielce-01", "11195", 50.878998, 20.633692, "Kielce, ul. Targowa"),
    ("pl-aq-rzeszow-01", "10125", 50.040675, 22.004656, "Rzeszów, Al. Piłsudskiego"),
    ("pl-aq-bielsko-01", "10158", 49.802075, 19.04861, "Bielsko-Biała, ul. Partyzantów"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"GIOŚ {_station}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (GIOŚ - EKOINFONET · CC BY 4.0)",
        "kind": "point", "mode": "live",
    }

# SYKE Finland hydrology (CC BY 4.0 — cite Syke)
for _did, _paikka, _lat, _lon, _place in (
    ("syke-vantaa-01", "1097", 60.2375, 24.9872, "Vantaa / Oulunkylä"),
    ("syke-tampere-01", "1160", 61.5000, 23.7661, "Tammerkoski, Tampere"),
    ("syke-vaajakoski-01", "1018", 62.2444, 25.8911, "Leppävesi, Vaajakoski"),
    ("syke-oulu-01", "1314", 65.0222, 25.4769, "Merikoski, Oulu"),
    ("syke-montta-01", "1313", 64.8200, 26.0183, "Montta, Oulujoki"),
    ("syke-kemi-01", "1388", 65.7922, 24.5492, "Isohaara, Kemijoki"),
    ("syke-petajaskoski-01", "1383", 66.2714, 25.3408, "Petäjäskoski, Kemijoki"),
    ("syke-seitakorva-01", "1364", 66.4750, 27.3567, "Seitakorva, Kemijoki"),
    ("syke-onki-01", "937", 63.2200, 27.2067, "Onkivesi, Viannonkoski"),
    ("syke-pielisjoki-01", "919", 62.7692, 30.1339, "Pielisjoki, Kaltimo"),
    ("syke-harjavalta-01", "1188", 61.3372, 22.1175, "Harjavalta, Kokemäenjoki"),
    ("syke-skatila-01", "1214", 63.0917, 21.8878, "Skatila, Kyrönjoki"),
):
    STATION_CATALOG[_did] = {
        "layer": "river", "label": f"SYKE {_paikka}",
        "capability": "gaia.river.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Syke · CC BY 4.0)",
        "kind": "point", "mode": "live",
    }

# ČHMÚ Czech PM2.5 (CC BY 4.0 — cite ČHMÚ; ≠ cz-wx-* weather)
for _did, _reg, _lat, _lon, _place in (
    ("cz-aq-prague-libus-01", "40288", 50.0073, 14.4459, "Praha 4-Libuš"),
    ("cz-aq-prague-stodulky-01", "867319", 50.0461, 14.3314, "Praha 5-Stodůlky"),
    ("cz-aq-prague-holesovice-01", "1668670", 50.1088, 14.4437, "Praha 7-Holešovice"),
    ("cz-aq-brno-detska-01", "1316708", 49.2027, 16.6163, "Brno-Dětská nemocnice"),
    ("cz-aq-brno-turany-01", "40798", 49.1490, 16.6962, "Brno-Tuřany"),
    ("cz-aq-ostrava-poruba-01", "1845613", 49.8253, 18.1593, "Ostrava-Poruba ČHMÚ"),
    ("cz-aq-budejovice-01", "40743", 48.9844, 14.4657, "České Budějovice"),
    ("cz-aq-plzen-01", "1337515", 49.7686, 13.4234, "Plzeň-Doubravka"),
    ("cz-aq-hradec-01", "41179", 50.1954, 15.8464, "Hradec Králové-Brněnská"),
    ("cz-aq-pardubice-01", "41101", 50.0240, 15.7635, "Pardubice Dukla"),
    ("cz-aq-liberec-01", "1367196", 50.7551, 15.0700, "Liberec-Rochlice"),
    ("cz-aq-zlin-01", "41229", 49.2329, 17.6672, "Zlín"),
    ("cz-aq-kladno-01", "41050", 50.1439, 14.1018, "Kladno-střed města"),
    ("cz-aq-most-01", "40369", 50.5104, 13.6453, "Most"),
    ("cz-aq-karvina-01", "1366434", 49.8638, 18.5515, "Karviná"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"ČHMÚ {_reg}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (ČHMÚ · CC BY 4.0)",
        "kind": "point", "mode": "live",
    }

# UBA Germany PM2.5 (dl-de/by-2.0 — Umweltbundesamt mit Daten der Messnetze der Länder und des Bundes)
for _did, _code, _lat, _lon, _place in (
    ("de-aq-berlin-01", "DEBE010", 52.5430, 13.3493, "Berlin Wedding"),
    ("de-aq-hamburg-01", "DEHH008", 53.5641, 9.9679, "Hamburg Sternschanze"),
    ("de-aq-munich-01", "DEBY039", 48.1545, 11.5547, "München/Lothstraße"),
    ("de-aq-cologne-01", "DENW053", 51.0193, 6.8846, "Köln-Chorweiler"),
    ("de-aq-frankfurt-01", "DEHE008", 50.1253, 8.7463, "Frankfurt Ost"),
    ("de-aq-stuttgart-01", "DEBW013", 48.8088, 9.2297, "Stuttgart-Bad Cannstatt"),
    ("de-aq-dusseldorf-01", "DENW071", 51.2492, 6.7324, "Düsseldorf-Lörick"),
    ("de-aq-leipzig-01", "DESN059", 51.3179, 12.2974, "Leipzig-West"),
    ("de-aq-dresden-01", "DESN092", 51.0361, 13.7302, "Dresden-Winckelmannstr."),
    ("de-aq-hannover-01", "DENI054", 52.3629, 9.7061, "Hannover"),
    ("de-aq-nuremberg-01", "DEBY058", 49.4622, 11.0248, "Nürnberg/Muggenhof"),
    ("de-aq-bremen-01", "DEHB002", 53.0600, 8.9170, "Bremen-Ost"),
    ("de-aq-essen-01", "DENW024", 51.4965, 6.9810, "Essen-Vogelheim"),
    ("de-aq-dortmund-01", "DENW008", 51.5369, 7.4574, "Dortmund-Eving"),
    ("de-aq-bonn-01", "DENW062", 50.7536, 7.0826, "Bonn-Auerberg"),
    ("de-aq-mainz-01", "DERP009", 49.9950, 8.2740, "Mainz-Zitadelle"),
    ("de-aq-mannheim-01", "DEBW005", 49.5441, 8.4653, "Mannheim-Nord"),
    ("de-aq-karlsruhe-01", "DEBW081", 49.0286, 8.3556, "Karlsruhe-Nordwest"),
    ("de-aq-augsburg-01", "DEBY007", 48.3766, 10.8884, "Augsburg/Bourges-Platz"),
    ("de-aq-freiburg-01", "DEBW084", 48.0015, 7.8321, "Freiburg"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"UBA {_code}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Umweltbundesamt · dl-de/by-2.0)",
        "kind": "point", "mode": "live",
    }

# P11 — Iberia / Alps / Taiwan / Baltics / HK AQHI (all kind=point)
for _did, _code, _lat, _lon, _place, _source in (
    ("aemet-wx-madrid-01", "3195", 40.4117, -3.6781, "Madrid Retiro", "AEMET · Fuente: AEMET"),
    ("aemet-wx-barajas-01", "3129", 40.4667, -3.5556, "Madrid-Barajas", "AEMET · Fuente: AEMET"),
    ("aemet-wx-barcelona-01", "0076", 41.2928, 2.0700, "Barcelona Aeropuerto", "AEMET · Fuente: AEMET"),
    ("aemet-wx-valencia-01", "8416", 39.4806, -0.3664, "Valencia", "AEMET · Fuente: AEMET"),
    ("aemet-wx-sevilla-01", "5783", 37.4167, -5.8981, "Sevilla San Pablo", "AEMET · Fuente: AEMET"),
    ("aemet-wx-malaga-01", "6156A", 36.6667, -4.4881, "Málaga Aeropuerto", "AEMET · Fuente: AEMET"),
    ("aemet-wx-bilbao-01", "1024E", 43.3011, -2.9106, "Bilbao Aeropuerto", "AEMET · Fuente: AEMET"),
    ("aemet-wx-zaragoza-01", "9434", 41.6667, -1.0167, "Zaragoza Aeropuerto", "AEMET · Fuente: AEMET"),
    ("aemet-wx-palma-01", "B278", 39.5611, 2.6267, "Palma de Mallorca", "AEMET · Fuente: AEMET"),
    ("aemet-wx-grancanaria-01", "C449C", 27.9319, -15.3867, "Gran Canaria / Gando", "AEMET · Fuente: AEMET"),
    ("aemet-wx-acoruna-01", "1387", 43.3667, -8.4167, "A Coruña", "AEMET · Fuente: AEMET"),
    ("aemet-wx-alicante-01", "8025", 38.3667, -0.4944, "Alicante", "AEMET · Fuente: AEMET"),
    ("aemet-wx-valladolid-01", "2444", 41.6519, -4.7286, "Valladolid", "AEMET · Fuente: AEMET"),
    ("aemet-wx-santander-01", "1111X", 43.4281, -3.8314, "Santander", "AEMET · Fuente: AEMET"),
    ("aemet-wx-pamplona-01", "9263D", 42.7700, -1.6464, "Pamplona", "AEMET · Fuente: AEMET"),
    ("ch-wx-zurich-01", "Zürich / Fluntern", 47.3810, 8.5673, "Zürich / Fluntern", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-geneva-01", "Genève / Cointrin", 46.2485, 6.1223, "Genève / Cointrin", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-bern-01", "Bern / Zollikofen", 46.9907, 7.4640, "Bern / Zollikofen", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-basel-01", "Basel / Binningen", 47.5411, 7.5836, "Basel / Binningen", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-lugano-01", "Lugano", 46.0038, 8.9601, "Lugano", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-sion-01", "Sion", 46.2175, 7.3153, "Sion", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-luzern-01", "Luzern", 47.0364, 8.3010, "Luzern", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-chur-01", "Chur", 46.8704, 9.5306, "Chur", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-davos-01", "Davos", 46.8130, 9.8435, "Davos", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-stgallen-01", "St. Gallen", 47.4254, 9.3985, "St. Gallen", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-payerne-01", "Payerne", 46.8116, 6.9424, "Payerne", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-locarno-01", "Locarno / Monti", 46.1722, 8.7875, "Locarno / Monti", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-interlaken-01", "Interlaken", 46.6720, 7.8704, "Interlaken", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-jungfraujoch-01", "Jungfraujoch", 46.5475, 7.9851, "Jungfraujoch", "MeteoSwiss · CC BY 4.0"),
    ("ch-wx-saentis-01", "Säntis", 47.2494, 9.3434, "Säntis", "MeteoSwiss · CC BY 4.0"),
    ("cwa-wx-taipei-01", "46692", 25.0378, 121.5149, "Taipei", "CWA · OGDL 1.0"),
    ("cwa-wx-taichung-01", "46749", 24.1457, 120.6841, "Taichung", "CWA · OGDL 1.0"),
    ("cwa-wx-tainan-01", "46741", 22.9933, 120.2048, "Tainan", "CWA · OGDL 1.0"),
    ("cwa-wx-kaohsiung-01", "46744", 22.5660, 120.3078, "Kaohsiung", "CWA · OGDL 1.0"),
    ("cwa-wx-hualien-01", "46699", 23.9751, 121.6133, "Hualien", "CWA · OGDL 1.0"),
    ("cwa-wx-taitung-01", "46766", 22.7522, 121.1546, "Taitung", "CWA · OGDL 1.0"),
    ("cwa-wx-keelung-01", "46694", 25.1333, 121.7333, "Keelung", "CWA · OGDL 1.0"),
    ("cwa-wx-hengchun-01", "46759", 21.9583, 120.7444, "Hengchun", "CWA · OGDL 1.0"),
    ("cwa-wx-yilan-01", "46708", 24.7640, 121.7565, "Yilan", "CWA · OGDL 1.0"),
    ("cwa-wx-penghu-01", "46695", 23.5656, 119.5631, "Penghu Magong", "CWA · OGDL 1.0"),
    ("cwa-wx-hsinchu-01", "46757", 24.8278, 120.9736, "Hsinchu", "CWA · OGDL 1.0"),
    ("cwa-wx-chiayi-01", "46753", 23.4969, 120.4328, "Chiayi", "CWA · OGDL 1.0"),
    ("mf-wx-paris-01", "07149", 48.8217, 2.3378, "Paris-Montsouris", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-marseille-01", "07650", 43.4367, 5.2164, "Marignane", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-lyon-01", "07481", 45.7264, 4.9417, "Lyon-Bron", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-nice-01", "07690", 43.6489, 7.2092, "Nice", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-bordeaux-01", "07510", 44.8308, -0.6914, "Bordeaux-Mérignac", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-toulouse-01", "07630", 43.6211, 1.3789, "Toulouse-Blagnac", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-lille-01", "07015", 50.5700, 3.0975, "Lille-Lesquin", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-brest-01", "07110", 48.4442, -4.4120, "Brest-Guipavas", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-strasbourg-01", "07190", 48.5494, 7.6403, "Strasbourg-Entzheim", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-nantes-01", "07222", 47.1500, -1.6089, "Nantes-Bouguenais", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-perpignan-01", "07607", 42.7369, 2.8728, "Perpignan", "Météo-France DPObs · Etalab OL 2.0"),
    ("mf-wx-clermont-01", "07460", 45.7867, 3.1492, "Clermont-Ferrand", "Météo-France DPObs · Etalab OL 2.0"),
    ("ee-wx-tallinn-01", "Tallinn-Harku", 59.3981, 24.6029, "Tallinn-Harku", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-tartu-01", "Tartu-Tõravere", 58.2641, 26.4613, "Tartu-Tõravere", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-parnu-01", "Pärnu", 58.3846, 24.4852, "Pärnu", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-narva-01", "Narva", 59.3895, 28.1093, "Narva", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-kuressaare-01", "Kuressaare linn", 58.2642, 22.4894, "Kuressaare linn", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-voru-01", "Võru", 57.8463, 27.0195, "Võru", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-johvi-01", "Jõhvi", 59.3290, 27.3983, "Jõhvi", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-viljandi-01", "Viljandi", 58.3778, 25.6002, "Viljandi", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-haapsalu-01", "Haapsalu", 58.9453, 23.5553, "Haapsalu", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-kunda-01", "Kunda", 59.5214, 26.5414, "Kunda", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-valga-01", "Valga", 57.7900, 26.0377, "Valga", "Estonian Weather Service · CC BY 4.0"),
    ("ee-wx-vilsandi-01", "Vilsandi", 58.3828, 21.8142, "Vilsandi", "Estonian Weather Service · CC BY 4.0"),
    ("is-wx-reykjavik-01", "1470", 64.1288, -21.9082, "Reykjavík", "Iceland IMO · ODC-By"),
    ("is-wx-keflavik-01", "1350", 63.9829, -22.6005, "Keflavíkurflugvöllur", "Iceland IMO · ODC-By"),
    ("is-wx-akureyri-01", "3471", 65.6961, -18.1113, "Akureyri Krossanesbraut", "Iceland IMO · ODC-By"),
    ("is-wx-egilsstadir-01", "4271", 65.2762, -14.4046, "Egilsstaðaflugvöllur", "Iceland IMO · ODC-By"),
    ("is-wx-stykkisholmur-01", "2050", 65.0717, -22.7324, "Stykkishólmur", "Iceland IMO · ODC-By"),
    ("is-wx-hofn-01", "5544", 64.2691, -15.2135, "Höfn í Hornafirði", "Iceland IMO · ODC-By"),
    ("is-wx-vestmannaeyjar-01", "6015", 63.4359, -20.2758, "Vestmannaeyjabær", "Iceland IMO · ODC-By"),
    ("is-wx-selfoss-01", "6300", 63.9355, -20.9707, "Selfoss", "Iceland IMO · ODC-By"),
    ("is-wx-husavik-01", "3696", 66.0418, -17.3281, "Húsavík", "Iceland IMO · ODC-By"),
    ("is-wx-vik-01", "6049", 63.4224, -19.0019, "Vík í Mýrdal", "Iceland IMO · ODC-By"),
    ("is-wx-raufarhofn-01", "4828", 66.4560, -15.9527, "Raufarhöfn", "Iceland IMO · ODC-By"),
    ("is-wx-isafjordur-01", "2644", 66.0600, -23.1847, "Ísafjörður Tungudalur", "Iceland IMO · ODC-By"),
):
    STATION_CATALOG[_did] = {
        "layer": "weather", "label": _code, "capability": "gaia.weather.read@v1",
        "lat": _lat, "lon": _lon, "place": f"{_place} ({_source})",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("bafu-basel-01", "2289", 47.5594, 7.6167, "Rhein at Basel Rheinhalle"),
    ("bafu-rheinfelden-01", "2091", 47.5607, 7.7999, "Rhein at Rheinfelden"),
    ("bafu-rekingen-01", "2143", 47.5703, 8.3298, "Rhein at Rekingen"),
    ("bafu-diepoldsau-01", "2473", 47.3831, 9.6409, "Rhein at Diepoldsau Rietbrücke"),
    ("bafu-bern-01", "2135", 46.9331, 7.4480, "Aare at Bern Schönau"),
    ("bafu-thun-01", "2030", 46.7646, 7.6118, "Aare at Thun"),
    ("bafu-luzern-01", "2152", 47.0540, 8.2985, "Reuss at Luzern Geissmattbrücke"),
    ("bafu-sion-01", "2011", 46.2191, 7.3579, "Rhône at Sion"),
    ("bafu-porteduscex-01", "2009", 46.3496, 6.8886, "Rhône at Porte du Scex"),
    ("bafu-geneve-01", "2170", 46.1803, 6.1593, "Arve at Genève Bout du Monde"),
    ("bafu-chancy-01", "2174", 46.1530, 5.9707, "Rhône at Chancy Aux Ripes"),
    ("bafu-mellingen-01", "2018", 47.4210, 8.2713, "Reuss at Mellingen"),
    ("bafu-brugg-01", "2016", 47.4825, 8.1949, "Aare at Brugg"),
    ("bafu-zurich-01", "2176", 47.3677, 8.5262, "Sihl at Zürich"),
    ("bafu-branson-01", "2024", 46.1257, 7.0913, "Rhône at Branson"),
):
    STATION_CATALOG[_did] = {
        "layer": "river", "label": f"BAFU {_code}",
        "capability": "gaia.river.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (BAFU/FOEN · OGD-CH Open-Use; geodetic m a.s.l.)",
        "kind": "point", "mode": "live",
    }

for _did, _place, _lat, _lon in (
    ("hk-aqhi-centralwestern-01", "Central/Western", 22.2849, 114.1444),
    ("hk-aqhi-southern-01", "Southern", 22.2475, 114.1661),
    ("hk-aqhi-eastern-01", "Eastern", 22.2828, 114.2194),
    ("hk-aqhi-kwuntong-01", "Kwun Tong", 22.3119, 114.2311),
    ("hk-aqhi-shamshuipo-01", "Sham Shui Po", 22.3303, 114.1594),
    ("hk-aqhi-kwaichung-01", "Kwai Chung", 22.3572, 114.1297),
    ("hk-aqhi-tsuenwan-01", "Tsuen Wan", 22.3717, 114.1144),
    ("hk-aqhi-tseungkwano-01", "Tseung Kwan O", 22.3178, 114.2594),
    ("hk-aqhi-yuenlong-01", "Yuen Long", 22.4447, 114.0225),
    ("hk-aqhi-tuenmun-01", "Tuen Mun", 22.3911, 113.9769),
    ("hk-aqhi-tungchung-01", "Tung Chung", 22.2889, 113.9436),
    ("hk-aqhi-taipo-01", "Tai Po", 22.4511, 114.1644),
    ("hk-aqhi-shatin-01", "Sha Tin", 22.3764, 114.1847),
    ("hk-aqhi-north-01", "North", 22.4967, 114.1283),
    ("hk-aqhi-tapmun-01", "Tap Mun", 22.4714, 114.3608),
    ("hk-aqhi-causewaybay-01", "Causeway Bay", 22.2800, 114.1850),
    ("hk-aqhi-central-01", "Central", 22.2819, 114.1581),
    ("hk-aqhi-mongkok-01", "Mong Kok", 22.3225, 114.1683),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"HK AQHI {_place}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (EPD AQHI · DATA.GOV.HK; not PM2.5)",
        "kind": "point", "mode": "live",
    }

# P12 — Alps / Baltics / FR warning+grid / IE / JP / BR / CZ / KR (kind=point)
for _did, _code, _lat, _lon, _place, _source in (
    ("at-wx-wien-01", "11035", 48.2486, 16.3564, "Wien/Hohe Warte", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-graz-01", "11240", 46.9806, 15.4400, "Graz-Thalerhof", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-innsbruck-01", "11320", 47.2600, 11.3842, "Innsbruck/Universität", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-salzburg-01", "11150", 47.7894, 13.0086, "Salzburg-Flughafen", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-linz-01", "11010", 48.2353, 14.1881, "Linz/Hörsching", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-klagenfurt-01", "11331", 46.6483, 14.3183, "Klagenfurt-Flughafen", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-bregenz-01", "11101", 47.4992, 9.7461, "Bregenz", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-eisenstadt-01", "11190", 47.8542, 16.5383, "Eisenstadt", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-stpoelten-01", "11389", 48.1997, 15.6311, "St.Pölten Landhaus", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-wienstadt-01", "11034", 48.1983, 16.3669, "Wien-Innere Stadt", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-villach-01", "11213", 46.6181, 13.8739, "Villach", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-lienz-01", "11204", 46.8256, 12.8064, "Lienz", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-linzstadt-01", "11060", 48.2964, 14.2856, "Linz-Stadt", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-wienerneustadt-01", "11182", 47.8322, 16.2314, "Wiener Neustadt", "GeoSphere TAWES · CC BY 4.0"),
    ("at-wx-innsbruckapt-01", "11121", 47.2600, 11.3567, "Innsbruck-Flughafen", "GeoSphere TAWES · CC BY 4.0"),
    ("lt-wx-vilnius-01", "vilniaus-ams", 54.6260, 25.1071, "Vilnius", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-kaunas-01", "kauno-ams", 54.8840, 23.8359, "Kaunas", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-klaipeda-01", "klaipedos-ams", 55.7314, 21.0916, "Klaipėda", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-siauliai-01", "siauliu-ams", 55.9422, 23.3311, "Šiauliai", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-panevezys-01", "panevezio-ams", 55.7352, 24.4172, "Panevėžys", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-alytus-01", "alytaus-ams", 54.4124, 24.0633, "Alytus", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-utena-01", "utenos-ams", 55.5153, 25.5897, "Utena", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-marijampole-01", "marijampoles-ams", 54.5289, 23.3518, "Marijampolė", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-telsiai-01", "telsiu-ams", 55.9912, 22.2567, "Telšiai", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-taurage-01", "taurages-ams", 55.2568, 22.2780, "Tauragė", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-nida-01", "nidos-ams", 55.3022, 21.0074, "Nida", "LHMT · CC BY-SA 4.0"),
    ("lt-wx-mazeikiai-01", "mazeikiu-ams", 56.3539, 22.3177, "Mažeikiai", "LHMT · CC BY-SA 4.0"),
    ("lv-wx-riga-01", "RIGASLU", 56.9548, 24.1047, "Rīga Universitāte", "LVGMC · CC0-1.0"),
    ("lv-wx-daugavpils-01", "RIDM99MS", 55.8700, 26.6175, "Daugavpils", "LVGMC · CC0-1.0"),
    ("lv-wx-liepaja-01", "RILP99PA", 56.4754, 21.0206, "Liepāja", "LVGMC · CC0-1.0"),
    ("lv-wx-ventspils-01", "RIVE99PA", 57.3956, 21.5372, "Ventspils", "LVGMC · CC0-1.0"),
    ("lv-wx-jelgava-01", "RIJE99PA", 56.5569, 23.9642, "Jelgava", "LVGMC · CC0-1.0"),
    ("lv-wx-rezekne-01", "RIREZEKN", 56.4800, 27.3572, "Rēzekne", "LVGMC · CC0-1.0"),
    ("lv-wx-aluksne-01", "RIAL99MS", 57.4396, 27.0354, "Alūksne", "LVGMC · CC0-1.0"),
    ("lv-wx-saldus-01", "RISA99PA", 56.7103, 22.4267, "Saldus", "LVGMC · CC0-1.0"),
    ("jp-wx-tokyo-01", "44132", 35.6917, 139.7500, "Tokyo", "JMA AMeDAS · Public Data License"),
    ("jp-wx-osaka-01", "62078", 34.6817, 135.5183, "Osaka", "JMA AMeDAS · Public Data License"),
    ("jp-wx-sapporo-01", "14163", 43.0600, 141.3283, "Sapporo", "JMA AMeDAS · Public Data License"),
    ("jp-wx-fukuoka-01", "82182", 33.5817, 130.3750, "Fukuoka", "JMA AMeDAS · Public Data License"),
    ("jp-wx-nagoya-01", "51106", 35.1667, 136.9650, "Nagoya", "JMA AMeDAS · Public Data License"),
    ("jp-wx-kyoto-01", "61286", 35.0133, 135.7317, "Kyoto", "JMA AMeDAS · Public Data License"),
    ("jp-wx-hiroshima-01", "67437", 34.3983, 132.4617, "Hiroshima", "JMA AMeDAS · Public Data License"),
    ("jp-wx-sendai-01", "34392", 38.2617, 140.8967, "Sendai", "JMA AMeDAS · Public Data License"),
    ("jp-wx-naha-01", "91197", 26.2067, 127.6867, "Naha", "JMA AMeDAS · Public Data License"),
    ("jp-wx-niigata-01", "54232", 37.8933, 139.0183, "Niigata", "JMA AMeDAS · Public Data License"),
    ("jp-wx-kagoshima-01", "88317", 31.5550, 130.5467, "Kagoshima", "JMA AMeDAS · Public Data License"),
    ("jp-wx-kanazawa-01", "56227", 36.5883, 136.6333, "Kanazawa", "JMA AMeDAS · Public Data License"),
    ("jp-wx-takamatsu-01", "72086", 34.3183, 134.0533, "Takamatsu", "JMA AMeDAS · Public Data License"),
    ("cz-wx-praha-01", "0-20000-0-11518", 50.100278, 14.255556, "Praha-Ruzyně", "CHMU · CC BY 4.0"),
    ("cz-wx-brno-01", "0-20000-0-11723", 49.153056, 16.688889, "Brno-Tuřany", "CHMU · CC BY 4.0"),
    ("cz-wx-ostrava-01", "0-20000-0-11782", 49.691944, 18.112778, "Ostrava-Mošnov", "CHMU · CC BY 4.0"),
    ("cz-wx-plzen-01", "0-20000-0-11450", 49.764722, 13.378889, "Plzeň-Mikulka", "CHMU · CC BY 4.0"),
    ("cz-wx-liberec-01", "0-20000-0-11603", 50.76972, 15.02389, "Liberec", "CHMU · CC BY 4.0"),
    ("cz-wx-olomouc-01", "0-203-0-11742", 49.5757644, 17.2839678, "Olomouc-Holice", "CHMU · CC BY 4.0"),
    ("cz-wx-budejovice-01", "0-20000-0-11546", 48.951944, 14.469722, "České Budějovice", "CHMU · CC BY 4.0"),
    ("cz-wx-hradec-01", "0-203-0-11649", 50.177649, 15.838452, "Hradec Králové", "CHMU · CC BY 4.0"),
    ("kr-wx-seoul-01", "108", 37.5714, 126.9658, "Seoul", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-busan-01", "159", 35.1047, 129.0320, "Busan", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-incheon-01", "112", 37.4777, 126.6249, "Incheon", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-daegu-01", "143", 35.8780, 128.6530, "Daegu", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-gwangju-01", "156", 35.1730, 126.8910, "Gwangju", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-daejeon-01", "133", 36.3720, 127.3720, "Daejeon", "KMA ASOS · Public Nuri Type 1"),
    ("kr-wx-jeju-01", "184", 33.5141, 126.5297, "Jeju", "KMA ASOS · Public Nuri Type 1"),
):
    STATION_CATALOG[_did] = {
        "layer": "weather", "label": _code, "capability": "gaia.weather.read@v1",
        "lat": _lat, "lon": _lon, "place": f"{_place} ({_source})",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place, _source in (
    ("lt-hydro-kaunas-01", "kauno-vms", 54.8821, 23.9269, "Nemunas at Kaunas", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-druskininkai-01", "druskininku-vms", 54.0187, 23.9836, "Nemunas at Druskininkai", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-smalininkai-01", "smalininku-vms", 55.0723, 22.5859, "Nemunas at Smalininkai", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-panemune-01", "panemunes-vms", 55.0865, 21.9028, "Nemunas at Panemunė", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-vilnius-01", "vilniaus-neris-vms", 54.6919, 25.2763, "Neris at Vilnius", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-jonava-01", "jonavos-vms", 55.0750, 24.2920, "Neris at Jonava", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-birstonas-01", "birstono-vms", 54.6135, 24.0336, "Kauno marios at Birštonas", "LHMT · CC BY-SA 4.0"),
    ("lt-hydro-lampedziai-01", "lampedziu-vms", 54.9064, 23.8176, "Nemunas at Lampėdžiai", "LHMT · CC BY-SA 4.0"),
    ("lv-hydro-riga-01", "HD073810", 57.0325, 24.1339, "Daugava at Rīga", "LVGMC · CC0-1.0"),
    ("lv-hydro-daugavpils-01", "HD073141", 55.8614, 26.5211, "Daugava at Daugavpils", "LVGMC · CC0-1.0"),
    ("lv-hydro-jekabpils-01", "HD073151", 56.4978, 25.8914, "Daugava at Jēkabpils", "LVGMC · CC0-1.0"),
    ("lv-hydro-ogre-01", "HD073401", 56.8128, 24.6417, "Daugava at Ogre", "LVGMC · CC0-1.0"),
    ("lv-hydro-plavinas-01", "HD073904", 56.6164, 25.7297, "Daugava at Pļaviņas", "LVGMC · CC0-1.0"),
    ("lv-hydro-jelgava-01", "HD073801", 56.6550, 23.7350, "Lielupe at Jelgava", "LVGMC · CC0-1.0"),
    ("ie-river-athlone-01", "26027", 53.4215, -7.9408, "Shannon at Athlone", "OPW · CC BY 4.0"),
    ("ie-river-shannonbridge-01", "26028", 53.2799, -8.0496, "Shannon at Shannonbridge", "OPW · CC BY 4.0"),
    ("ie-river-galway-01", "30099", 53.2780, -9.0563, "Corrib at Galway Barrage", "OPW · CC BY 4.0"),
    ("ie-river-limerick-01", "24063", 52.6585, -8.6445, "Shannon at Limerick Dock", "OPW · CC BY 4.0"),
    ("ie-river-carlow-01", "14001", 52.8342, -6.9380, "Barrow at Carlow", "OPW · CC BY 4.0"),
    ("ie-river-nore-01", "15002", 52.6534, -7.2504, "Nore at John's Bridge", "OPW · CC BY 4.0"),
    ("ie-river-carricksuir-01", "16062", 52.3441, -7.4104, "Suir at Carrick-on-Suir", "OPW · CC BY 4.0"),
    ("ie-river-boyne-01", "7007", 53.4531, -6.9588, "Boyne Aqueduct", "OPW · CC BY 4.0"),
    ("ie-river-trim-01", "7005", 53.5564, -6.7918, "Boyne at Trim", "OPW · CC BY 4.0"),
    ("ie-river-enniscorthy-01", "12002", 52.5023, -6.5669, "Slaney at Enniscorthy", "OPW · CC BY 4.0"),
    ("ie-river-shannonapt-01", "27069", 52.6787, -8.9179, "Shannon Airport", "OPW · CC BY 4.0"),
    ("ie-river-dundalk-01", "6061", 54.0077, -6.3855, "Dundalk Port", "OPW · CC BY 4.0"),
    ("ie-river-fermoy-01", "18106", 52.1386, -8.2766, "Blackwater at Fermoy", "OPW · CC BY 4.0"),
    ("ie-river-carrickshannon-01", "26324", 53.9432, -8.0956, "Shannon at Carrick-on-Shannon", "OPW · CC BY 4.0"),
    ("ie-river-barrow-01", "14022", 52.8461, -6.9318, "Barrow New Bridge", "OPW · CC BY 4.0"),
    ("ie-river-duleek-01", "8011", 53.6562, -6.4077, "Nanny at Duleek", "OPW · CC BY 4.0"),
):
    STATION_CATALOG[_did] = {
        "layer": "river", "label": f"{_code}",
        "capability": "gaia.river.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} ({_source})",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("vic-meuse-01", "2", 49.1193, 6.1757, "Meuse-Moselle"),
    ("vic-rhin-01", "3", 48.5734, 7.7521, "Rhin-Sarre"),
    ("vic-seineaval-01", "4", 49.4431, 1.0993, "Seine aval-Côtiers Normands"),
    ("vic-seineamont-01", "6", 48.2973, 4.0744, "Seine amont-Marne amont"),
    ("vic-seinemoy-01", "7", 48.8566, 2.3522, "Seine moyenne-Yonne-Loing"),
    ("vic-vilaine-01", "8", 48.1173, -1.6778, "Vilaine-Côtiers Bretons"),
    ("vic-maine-01", "9", 47.2184, -1.5536, "Maine-Loire aval"),
    ("vic-rhoneamont-01", "18", 45.7640, 4.8357, "Rhône amont-Saône"),
    ("vic-alpes-01", "19", 45.1885, 5.7245, "Alpes du Nord"),
    ("vic-delta-01", "20", 43.9493, 4.8055, "Grand Delta"),
    ("vic-medouest-01", "21", 43.6108, 3.8767, "Méditerranée Ouest"),
    ("vic-medest-01", "22", 43.7102, 7.2620, "Méditerranée Est"),
    ("vic-garonne-01", "25", 43.6047, 1.4442, "Garonne-Tarn-Lot"),
    ("vic-corse-01", "26", 41.9267, 8.7369, "Méditerranée Est Corse"),
    ("vic-nord-01", "29", 50.6292, 3.0573, "Bassins du Nord"),
    ("vic-loire-01", "30", 47.9029, 1.9093, "Loire-Allier-Cher-Indre"),
    ("vic-vienne-01", "31", 46.5802, 0.3404, "Vienne-Charente-Atlantique"),
    ("vic-gironde-01", "32", 44.8378, -0.5792, "Gironde-Adour-Dordogne"),
    ("vic-guyane-01", "973", 4.9371, -52.3260, "Guyane"),
):
    STATION_CATALOG[_did] = {
        "layer": "flood", "label": f"VIC {_place}",
        "capability": "gaia.flood.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Vigicrues VIC · Etalab OL 2.0; WARNING, not Hub'Eau)",
        "kind": "point", "mode": "live",
    }

STATION_CATALOG["rte-grid-01"] = {
    "layer": "grid", "label": "RTE éCO2mix FR",
    "capability": "gaia.grid.read@v1", "lat": 48.8566, "lon": 2.3522,
    "place": "France national production-only CO₂ (Etalab OL 2.0; Paris pin)",
    "kind": "point", "mode": "live",
}
STATION_CATALOG["jma-quake-01"] = {
    "layer": "quake", "label": "JMA Earthquakes",
    "capability": "gaia.quake.read@v1", "lat": 36.0, "lon": 138.0,
    "place": "JMA official list.json (Public Data License; cite JMA; not p2pquake)",
    "kind": "event", "mode": "live",
}
STATION_CATALOG["jma-typhoon-01"] = {
    "layer": "cyclone", "label": "JMA Typhoon",
    "capability": "gaia.cyclone.read@v1", "lat": 20.0, "lon": 140.0,
    "place": "JMA NW-Pacific typhoon (Public Data License; cite JMA; not NHC/JTWC)",
    "kind": "event", "mode": "live",
}
STATION_CATALOG["gfm-flood-01"] = {
    "layer": "flood", "label": "Copernicus GFM",
    "capability": "gaia.flood.read@v1", "lat": 50.0, "lon": 10.0,
    "place": "GFM observed flood (CC BY 4.0; needs GAIA_GFM_TOKEN; not GloFAS)",
    "kind": "event", "mode": "live",
}

for _did, _code, _lat, _lon, _place in (
    ("eccc-hydro-ottawa-01", "LaSalle", 45.4280, -73.6700, "St. Lawrence at LaSalle"),
    ("eccc-hydro-credit-01", "Credit", 43.8167, -80.0167, "Credit River near Cataract"),
    ("eccc-hydro-calgary-01", "Calgary", 51.0450, -114.0719, "Bow River at Calgary"),
    ("eccc-hydro-fraser-01", "Hope", 49.3833, -121.4500, "Fraser River at Hope"),
    ("eccc-hydro-princealbert-01", "Prince Albert", 53.2000, -105.7500, "N. Saskatchewan at Prince Albert"),
    ("eccc-hydro-stillwater-01", "Stillwater", 45.1500, -62.0667, "St. Marys at Stillwater"),
    ("eccc-hydro-liard-01", "Fort Liard", 60.2333, -123.4667, "Liard River at Fort Liard"),
):
    STATION_CATALOG[_did] = {
        "layer": "river", "label": f"ECCC {_code}",
        "capability": "gaia.river.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (ECCC hydrometric · End-use Licence)",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("aurn-westminster-01", "WM0", 51.4947, -0.1319, "London Westminster"),
    ("aurn-camden-01", "CD1", 51.5442, -0.1753, "London Camden"),
    ("aurn-hackney-01", "HK6", 51.5589, -0.0737, "London Hackney"),
    ("aurn-towerhamlets-01", "TH2", 51.5225, -0.0422, "London Tower Hamlets"),
):
    STATION_CATALOG[_did] = {
        "layer": "air", "label": f"AURN {_code}",
        "capability": "gaia.air.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Defra AURN · OGL)",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("uhslc-unalaska-01", "41", 53.8800, -166.5367, "Unalaska"),
    ("uhslc-keywest-01", "242", 24.5533, -81.8083, "Key West"),
    ("uhslc-lamu-01", "149", -2.2676, 40.9027, "Lamu"),
    ("uhslc-frenchfrigate-01", "14", 23.8678, -166.2890, "French Frigate Shoals"),
):
    STATION_CATALOG[_did] = {
        "layer": "tide", "label": f"UHSLC {_place}",
        "capability": "gaia.tide.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (UHSLC FD gauge {_code})",
        "kind": "point", "mode": "live",
    }

for _did, _code, _lat, _lon, _place in (
    ("usace-keys-01", "KEYS", 36.1516667, -96.2516667, "Keystone Lake, OK"),
    ("usace-pine-01", "PINE", 34.1119444, -95.0794444, "Pine Creek Lake, OK"),
    ("usace-deni-01", "DENI", 33.8180556, -96.5722222, "Lake Texoma, TX/OK"),
    ("usace-huds-01", "HUDS", 36.2300934, -95.1821854, "Lake Hudson, OK"),
):
    STATION_CATALOG[_did] = {
        "layer": "reservoir", "label": f"USACE {_code}",
        "capability": "gaia.reservoir.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (USACE CWMS · U.S. PD)", "kind": "point", "mode": "live",
    }

# USBR RISE west reservoirs — coordinates mirror gaia/devices/live_usbr.py USBR_MESH.
for _did, _lat, _lon, _place in (
    ("usbr-mead-01", 36.0163, -114.7374, "Lake Mead, AZ/NV"),
    ("usbr-powell-01", 37.05778, -111.30332, "Lake Powell, UT/AZ"),
    ("usbr-shasta-01", 40.718, -122.42, "Shasta Lake, CA"),
    ("usbr-folsom-01", 38.683, -121.183, "Folsom Lake, CA"),
    ("usbr-flaming-gorge-01", 40.97789, -109.57304, "Flaming Gorge Reservoir, UT/WY"),
    ("usbr-navajo-01", 36.85932, -107.53047, "Navajo Reservoir, NM/CO"),
    ("usbr-elephant-butte-01", 33.22488, -107.17589, "Elephant Butte Reservoir, NM"),
    ("usbr-blue-mesa-01", 38.46421, -107.22457, "Blue Mesa Reservoir, CO"),
    ("usbr-trinity-01", 40.801, -122.762, "Trinity Lake, CA"),
    ("usbr-new-melones-01", 37.9481, -120.525, "New Melones Lake, CA"),
):
    STATION_CATALOG[_did] = {
        "layer": "reservoir", "label": f"USBR {_place}",
        "capability": "gaia.reservoir.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (USBR RISE · U.S. PD; elev/storage ≠ river gauge)",
        "kind": "point", "mode": "live",
    }

# CAMS-derived atmospheric cells: one device and one map point per coordinate.
for _cams_id, _cams_lat, _cams_lon, _cams_place in (
    ("ottawa", 45.4215, -75.6972, "Ottawa"),
    ("berlin", 52.5200, 13.4050, "Berlin"),
    ("delhi", 28.6139, 77.2090, "New Delhi"),
    ("tokyo", 35.6762, 139.6503, "Tokyo"),
    ("nairobi", -1.2921, 36.8219, "Nairobi"),
    ("sao-paulo", -23.5505, -46.6333, "São Paulo"),
):
    STATION_CATALOG[f"cams-{_cams_id}"] = {
        "layer": "atmosphere", "label": f"CAMS · {_cams_place}",
        "capability": "gaia.atmosphere.read@v1", "lat": _cams_lat, "lon": _cams_lon,
        "place": f"{_cams_place} aerosol/dust/pollen grid cell", "kind": "point", "mode": "live",
    }

for _dart in DART_STATIONS:
    STATION_CATALOG[str(_dart["device_id"])] = {
        "layer": "dart",
        "label": f"NOAA DART {_dart['station_id']}",
        "capability": "gaia.dart.read@v1",
        "lat": float(_dart["latitude"]),
        "lon": float(_dart["longitude"]),
        "place": f"{_dart['name']} · {_dart['owner']} (gauge; not a warning)",
        "kind": "point",
        "mode": "live",
    }

for _radnet in RADNET_STATIONS:
    _radnet_place = f"{_radnet['name']}, {_radnet['state']}"
    STATION_CATALOG[str(_radnet["device_id"])] = {
        "layer": "radnet", "label": f"EPA RadNet · {_radnet_place}",
        "capability": "gaia.radnet.read@v1",
        "lat": float(_radnet["latitude"]), "lon": float(_radnet["longitude"]),
        "place": f"{_radnet_place} approved hourly gamma monitor",
        "kind": "point", "mode": "live",
    }

for _soil_id, _soil_lat, _soil_lon, _soil_place in (
    ("ottawa", 45.4215, -75.6972, "Ottawa"),
    ("berlin", 52.5200, 13.4050, "Berlin"),
    ("delhi", 28.6139, 77.2090, "New Delhi"),
    ("tokyo", 35.6762, 139.6503, "Tokyo"),
    ("nairobi", -1.2921, 36.8219, "Nairobi"),
    ("sao-paulo", -23.5505, -46.6333, "São Paulo"),
):
    STATION_CATALOG[f"soil-{_soil_id}"] = {
        "layer": "soil", "label": f"CLMS soil · {_soil_place}",
        "capability": "gaia.soil_moisture.read@v1", "lat": _soil_lat, "lon": _soil_lon,
        "place": f"{_soil_place} CLMS SWI020 grid cell", "kind": "point", "mode": "live",
    }

for _solar_id, _solar_lat, _solar_lon, _solar_place in (
    ("ottawa", 45.4215, -75.6972, "Ottawa"),
    ("berlin", 52.5200, 13.4050, "Berlin"),
    ("delhi", 28.6139, 77.2090, "New Delhi"),
    ("tokyo", 35.6762, 139.6503, "Tokyo"),
    ("nairobi", -1.2921, 36.8219, "Nairobi"),
    ("sao-paulo", -23.5505, -46.6333, "São Paulo"),
):
    STATION_CATALOG[f"solar-{_solar_id}"] = {
        "layer": "solar", "label": f"NASA POWER solar · {_solar_place}",
        "capability": "gaia.solar.read@v1", "lat": _solar_lat, "lon": _solar_lon,
        "place": f"{_solar_place} POWER source grid cell", "kind": "point", "mode": "live",
    }

for _snow_id, _snow_lat, _snow_lon, _snow_place in (
    ("rainier", 46.7860, -121.7360, "Mount Rainier Paradise"),
    ("tahoe", 39.1700, -120.1400, "Tahoe west slope"),
    ("mammoth", 37.6400, -119.0000, "Mammoth Mountain"),
    ("rockies", 40.3428, -105.6836, "Rocky Mountain NP"),
    ("teton", 43.7904, -110.6818, "Grand Teton"),
    ("washington", 44.2706, -71.3033, "Mount Washington"),
):
    STATION_CATALOG[f"snow-{_snow_id}"] = {
        "layer": "snow", "label": f"NOHRSC snow · {_snow_place}",
        "capability": "gaia.snow.read@v1", "lat": _snow_lat, "lon": _snow_lon,
        "place": f"{_snow_place} SNODAS model cell", "kind": "point", "mode": "live",
    }

for _snotel_id, _snotel_lat, _snotel_lon, _snotel_name in (
    ("335", 39.80364, -105.77786, "Berthoud Summit"),
    ("415", 39.48917, -106.17154, "Copper Mountain"),
):
    STATION_CATALOG[f"snotel-{_snotel_id}"] = {
        "layer": "snow", "label": f"SNOTEL · {_snotel_name}",
        "capability": "gaia.snow.read@v1", "lat": _snotel_lat, "lon": _snotel_lon,
        "place": f"{_snotel_name}, Colorado", "kind": "point", "mode": "live",
    }

for _buoy_id, _buoy_lat, _buoy_lon, _buoy_name in (
    ("103976", 60.123333, 24.972833, "Helsinki Suomenlinna"),
    ("108126", 59.715833, 21.368333, "Utö Svartbådarna"),
    ("108499", 65.488750, 24.346467, "Kemi"),
    ("134220", 59.248167, 20.998333, "Northern Baltic Proper"),
    ("134221", 59.965000, 25.235000, "Gulf of Finland"),
    ("134246", 61.800100, 20.232670, "Bothnian Sea"),
):
    STATION_CATALOG[f"fmi-marine-{_buoy_id}"] = {
        "layer": "marine", "label": f"FMI wave buoy · {_buoy_name}",
        "capability": "gaia.marine.read@v1", "lat": _buoy_lat, "lon": _buoy_lon,
        "place": _buoy_name, "kind": "point", "mode": "live",
    }

for _lst_id, _lst_lat, _lst_lon, _lst_place in (
    ("ottawa", 45.4215, -75.6972, "Ottawa"),
    ("berlin", 52.5200, 13.4050, "Berlin"),
    ("delhi", 28.6139, 77.2090, "New Delhi"),
    ("tokyo", 35.6762, 139.6503, "Tokyo"),
    ("nairobi", -1.2921, 36.8219, "Nairobi"),
    ("sao-paulo", -23.5505, -46.6333, "São Paulo"),
):
    STATION_CATALOG[f"lst-{_lst_id}"] = {
        "layer": "land_temperature", "label": f"Sentinel-3 LST · {_lst_place}",
        "capability": "gaia.land_temperature.read@v1", "lat": _lst_lat, "lon": _lst_lon,
        "place": f"{_lst_place} SLSTR Level-2 1-km cell", "kind": "point", "mode": "live",
    }

# ``label`` = EN default; ``labels`` = EN/RU/ES/FR/ZH for map UI + landings.
# ── Day-ahead electricity prices: one GAIA SMARD relay per bidding zone ──────
# Mirrors gaia/gaia/devices/live_power.py SMARD_ZONES (tests/test_new_layers.py checks
# the two agree when GAIA is importable). A price belongs to the whole zone; the pin
# sits near its centre.
ATLAS_SMARD_ZONES: tuple[tuple[str, str, float, float], ...] = (
    ("DE-LU", "Germany / Luxembourg", 51.17, 10.45),
    ("AT", "Austria", 47.59, 14.14),
    ("BE", "Belgium", 50.64, 4.67),
    ("NO2", "Norway NO2 (south-west)", 58.97, 6.90),
    ("DK1", "Denmark DK1 (west)", 56.20, 9.00),
    ("DK2", "Denmark DK2 (east)", 55.50, 11.90),
    ("FR", "France", 46.60, 2.40),
    ("IT-North", "Italy North", 45.50, 9.80),
    ("NL", "Netherlands", 52.20, 5.50),
    ("PL", "Poland", 52.00, 19.40),
    ("SE4", "Sweden SE4 (south)", 56.00, 13.60),
    ("CH", "Switzerland", 46.80, 8.20),
    ("SI", "Slovenia", 46.10, 14.80),
    ("CZ", "Czechia", 49.80, 15.50),
    ("HU", "Hungary", 47.20, 19.40),
)
for _zone, _name, _lat, _lon in ATLAS_SMARD_ZONES:
    STATION_CATALOG[f"smard-price-{_zone.lower()}"] = {
        "layer": "power_price", "label": f"Power price {_zone}",
        "capability": "gaia.power.price.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_name} bidding zone (SMARD day-ahead · CC BY 4.0; wholesale, not a tariff)",
        "kind": "point", "mode": "live",
    }

# ── Sentinel-2 showcase pins: ONE GAIA device (s2-l2a-01) read at each pin ──────
# `gaia_device` names the fleet device the pin is read through, `query` the input that
# places the read; `min_ttl_s` keeps these expensive reads (STAC search + COG tiles,
# 4-14 s) to a few a day — scenes arrive every 2-5 days anyway.
_S2_PINS: tuple[tuple[str, float, float, str, int], ...] = (
    ("s2-tempelhof", 52.4730, 13.4020, "Tempelhofer Feld, Berlin — grassland", 60),
    ("s2-wannsee", 52.4318, 13.1730, "Wannsee, Berlin — lake", 60),
    ("s2-grandcanyon", 36.1000, -112.1100, "Grand Canyon, Arizona — bare rock", 60),
    ("s2-amazon", -3.4653, -62.2159, "Amazon rainforest, Brazil — forest", 120),
    ("s2-sahara", 23.4162, 25.6628, "Eastern Sahara, Egypt — desert", 60),
)
for _pid, _lat, _lon, _place, _age in _S2_PINS:
    STATION_CATALOG[_pid] = {
        "layer": "imagery", "label": f"Sentinel-2 · {_place.split(' — ')[0]}",
        "capability": "gaia.imagery.read@v1", "lat": _lat, "lon": _lon,
        "place": f"{_place} (Copernicus Sentinel-2 L2A; latest cloud-free pixel)",
        "kind": "point", "mode": "live",
        "gaia_device": "s2-l2a-01",
        "query": {"latitude": _lat, "longitude": _lon, "max_age_days": _age},
        "min_ttl_s": 6 * 3600,
    }

# ── Actuators: the demo plug GAIA switches when GAIA_ACTUATION_ENABLED=1 ────────
# Read like any meter (gaia.energy.read@v1); switched with gaia.actuate@v1, which is
# paid only for the effect its own meter then measures.
STATION_CATALOG["plug-sim-01"] = {
    "layer": "actuator", "label": "Demo heater plug",
    "capability": "gaia.energy.read@v1",
    "lat": _DEMO_LAT - 0.004, "lon": _DEMO_LON + 0.010,
    "place": "GAIA demo campus (sim) — switch it with gaia.actuate@v1 "
             "($0.05, paid only for the measured effect)",
    "kind": "point", "mode": "sim",
}


# Station coordinates match the official NOAA/NWS and Environment Agency registries.
for _id, _lat, _lon, _place in (
    ("pttp1", 40.439444444444, -80.010833333333, "Pittsburgh"),
    ("rmdv2", 37.563055555556, -77.547222222222, "Richmond-Westham"),
    ("vckm6", 32.315, -90.905833, "Vicksburg"),
    ("dlrt2", 29.330833333333, -100.92888888889, "Del Rio"),
):
    STATION_CATALOG[f"nwps-{_id}"] = {
        "layer": "river_forecast", "label": f"NWPS river forecast · {_place}",
        "capability": "gaia.river.forecast.read@v1", "lat": _lat, "lon": _lon,
        "place": _place, "kind": "point", "mode": "live",
    }

for _id, _lat, _lon, _place in (
    ("e70039", 52.473075, 1.750085, "Lowestoft"),
    ("e72639", 51.49999, -2.728468, "Avonmouth Portbury"),
    ("e70539", 53.31394, -4.62043, "Holyhead"),
    ("e70739", 57.14406, -2.08013, "Aberdeen"),
    ("e73839", 54.66518, -5.67045, "Bangor"),
):
    STATION_CATALOG[f"ea-tide-{_id}"] = {
        "layer": "tide", "label": f"EA tide gauge · {_place}",
        "capability": "gaia.tide.read@v1", "lat": _lat, "lon": _lon,
        "place": _place, "kind": "point", "mode": "live",
    }


for _did, _layer, _cap, _lat, _lon, _label, _place, _ttl, _kind in (
    ("bfs-odl-01", "radiation", "radiation.ambient", 52.52, 13.41,
     "BfS ambient gamma dose rate", "Germany", 300, "event"),
    ("entur-rail-vyg-01", "rail", "rail", 59.91, 10.75,
     "Entur · Vy train positions", "Norway", 90, "event"),
    ("swpc-drap-01", "hf_absorption", "hf.absorption", 0, 0,
     "NOAA SWPC D-RAP", "Global model grid", 120, "event"),
    *(
        (f"geonet-coastal-{_id}", "tide", "tide", _lat, _lon,
         f"GeoNet · {_name}", f"{_name}, New Zealand", 90, "point")
        for _id, _lat, _lon, _name in (
            ("auct", -36.8314, 174.7865, "Auckland"),
            ("wlgt", -41.2845, 174.7799, "Wellington"),
            ("taut", -37.6411, 176.1812, "Tauranga"),
            ("gist", -38.6754, 178.0229, "Gisborne"),
            ("jbtt", -43.9737, 168.6157, "Jackson Bay"),
        )
    ),
    *(
        (f"chmi-river-{_id}", "river", "river", _lat, _lon,
         f"CHMI · {_name}", f"{_name}, Czechia", 300, "point")
        for _id, _lat, _lon, _name in (
            ("042000", 50.0946613, 15.8067603, "Němčice"),
            ("101800", 50.2486875, 14.7753034, "Předměřice"),
            ("200100", 50.0274827, 14.3968736, "Praha–Chuchle"),
        )
    ),
    *(
        (f"smhi-ocean-{_id}", "ocean_obs", "ocean.observations", _lat, _lon,
         f"SMHI · {_name} · {_depth}", f"{_name}, Sweden", 600, "point")
        for _id, _lat, _lon, _name, _depth in (
            ("flinten16-8m", 55.561, 12.8095, "Flinten 16", "8 m"),
            ("flinten16-2m", 55.561, 12.8095, "Flinten 16", "2 m"),
            ("flinten7-8m", 55.5894, 12.8445, "Flinten 7", "8 m"),
            ("kalmar2-0m", 56.6589, 16.3782, "Kalmar 2", "0 m"),
        )
    ),
    *(
        (f"eccc-smoke-{_name.lower()}", "smoke_forecast", "smoke.forecast", _lat, _lon,
         f"ECCC smoke forecast · {_name}", _name, 300, "point")
        for _name, _lat, _lon in (
            ("Seattle", 47.610, -122.340),
            ("Toronto", 43.650, -79.380),
            ("Calgary", 51.050, -114.070),
        )
    ),
):
    STATION_CATALOG[_did] = {
        "layer": _layer, "label": _label, "capability": f"gaia.{_cap}.read@v1",
        "lat": _lat, "lon": _lon, "place": _place, "kind": _kind, "mode": "live",
        "max_ttl_s": _ttl,
    }


for _station_id, _lat, _lon, _name in (
    ("1060", 46.68124, 15.9953, "Gornja Radgona I"),
    ("3660", 46.05684, 14.82877, "Litija"),
    ("5078", 46.05542, 14.54443, "Moste I"),
    ("8080", 46.24748, 13.58641, "Kobarid I"),
):
    STATION_CATALOG[f"arso-river-{_station_id}"] = {
        "layer": "river", "capability": "gaia.river.read@v1", "kind": "point", "mode": "live",
        "label": f"ARSO · {_name}", "place": f"{_name}, Slovenia", "lat": _lat, "lon": _lon,
    }

for _station_id, _lat, _lon, _name in (
    ("bgo", 60.398046, 5.320487, "Bergen"),
    ("osl", 59.908559, 10.734510, "Oslo"),
    ("svg", 58.974339, 5.730121, "Stavanger"),
    ("tos", 69.646110, 18.954790, "Tromsø"),
    ("trd", 63.436484, 10.391669, "Trondheim"),
):
    STATION_CATALOG[f"kartverket-tide-{_station_id}"] = {
        "layer": "tide", "capability": "gaia.tide.read@v1", "kind": "point", "mode": "live",
        "label": f"Kartverket · {_name}", "place": f"{_name}, Norway", "lat": _lat, "lon": _lon,
    }

for _station_id, _lat, _lon, _name in (
    ("8726371", 27.620583, -82.65581, "Sunshine Skyway Bridge"),
    ("8545556", 39.952778, -75.13583, "Ben Franklin Bridge"),
    ("8575432", 38.993195, -76.382195, "Chesapeake Bay Bridge · Center Channel"),
):
    STATION_CATALOG[f"noaa-airgap-{_station_id}"] = {
        "layer": "bridge_clearance", "capability": "gaia.bridge.clearance.read@v1", "kind": "point",
        "mode": "live", "label": f"NOAA PORTS · {_name}", "place": _name, "lat": _lat, "lon": _lon,
        "max_ttl_s": 120,
    }

for _did, _layer, _cap, _lat, _lon, _label, _place, _ttl in (
    ("aoml-drifters-01", "ocean_drifters", "ocean.drifters", 0.0, 0.0,
     "NOAA AOML ocean drifters", "Global ocean", 300),
    ("ukpn-live-faults-01", "power_outages", "power.outages", 51.5074, -0.1278,
     "UK Power Networks Live Faults", "London, East and South East England", 120),
    ("toronto-road-restrictions-01", "road_events", "road.events", 43.6532, -79.3832,
     "City of Toronto road restrictions", "Toronto, Canada", 120),
    ("toronto-bikeshare-01", "bikeshare", "bikeshare", 43.6532, -79.3832,
     "Bike Share Toronto", "Toronto, Canada", 45),
):
    STATION_CATALOG[_did] = {
        "layer": _layer, "label": _label, "capability": f"gaia.{_cap}.read@v1",
        "lat": _lat, "lon": _lon, "place": _place, "kind": "region", "mode": "live",
        "max_ttl_s": _ttl,
    }


def _register_travel_and_alpine_points() -> None:
    """Fuel prices, airport programs, border waits, avalanche bulletins, IMIS snow, Danish grid."""
    # Coordinates mirror the GAIA device tables in gaia/devices/live_travel.py and live_alpine.py.
    fuel = (
        ("paris", 48.8566, 2.3522, "Paris"), ("lyon", 45.7640, 4.8357, "Lyon"),
        ("marseille", 43.2965, 5.3698, "Marseille"), ("toulouse", 43.6047, 1.4442, "Toulouse"),
        ("bordeaux", 44.8378, -0.5792, "Bordeaux"), ("lille", 50.6292, 3.0573, "Lille"),
        ("nantes", 47.2184, -1.5536, "Nantes"), ("strasbourg", 48.5734, 7.7521, "Strasbourg"),
        ("nice", 43.7102, 7.2620, "Nice"), ("rennes", 48.1173, -1.6778, "Rennes"),
        ("montpellier", 43.6108, 3.8767, "Montpellier"), ("grenoble", 45.1885, 5.7245, "Grenoble"),
    )
    airports = (
        ("ATL", 33.6297, -84.4422, "Atlanta Hartsfield-Jackson"), ("AUS", 30.1831, -97.6806, "Austin-Bergstrom"),
        ("BNA", 36.1105, -86.6881, "Nashville"), ("BOS", 42.3606, -71.0097, "Boston Logan"),
        ("BWI", 39.1733, -76.6840, "Baltimore-Washington"), ("CLT", 35.2225, -80.9543, "Charlotte Douglas"),
        ("DCA", 38.8472, -77.0345, "Washington Reagan National"), ("DEN", 39.8466, -104.6562, "Denver"),
        ("DFW", 32.8974, -97.0220, "Dallas-Fort Worth"), ("DTW", 42.2311, -83.3312, "Detroit Metro"),
        ("EWR", 40.6828, -74.1692, "Newark Liberty"), ("FLL", 26.0787, -80.1622, "Fort Lauderdale-Hollywood"),
        ("IAD", 38.9348, -77.4473, "Washington Dulles"), ("IAH", 29.9844, -95.3607, "Houston Bush"),
        ("JFK", 40.6392, -73.7639, "New York JFK"), ("LAS", 36.0719, -115.1634, "Las Vegas Reid"),
        ("LAX", 33.9382, -118.3866, "Los Angeles"), ("LGA", 40.7794, -73.8803, "New York LaGuardia"),
        ("MCO", 28.4182, -81.3241, "Orlando"), ("MDW", 41.7841, -87.7552, "Chicago Midway"),
        ("MIA", 25.7881, -80.3169, "Miami"), ("MSP", 44.8852, -93.2313, "Minneapolis-St Paul"),
        ("ORD", 41.9602, -87.9316, "Chicago O'Hare"), ("PHL", 39.8733, -75.2268, "Philadelphia"),
        ("PHX", 33.4278, -112.0037, "Phoenix Sky Harbor"), ("SAN", 32.7364, -117.1973, "San Diego"),
        ("SEA", 47.4447, -122.3144, "Seattle-Tacoma"), ("SFO", 37.6196, -122.3656, "San Francisco"),
        ("SLC", 40.7707, -111.9650, "Salt Lake City"), ("TPA", 27.9633, -82.5400, "Tampa"),
    )
    crossings = (
        ("250401", 32.54, -117.03, "San Ysidro", "Mexico"), ("250601", 32.55, -116.94, "Otay Mesa (passenger)", "Mexico"),
        ("250302", 32.66, -115.50, "Calexico West", "Mexico"), ("260401", 31.33, -110.94, "Nogales DeConcini", "Mexico"),
        ("240201", 31.76, -106.45, "El Paso Bridge of the Americas", "Mexico"),
        ("230402", 27.50, -99.50, "Laredo Bridge II", "Mexico"), ("230501", 26.10, -98.27, "Hidalgo", "Mexico"),
        ("535504", 25.90, -97.50, "Brownsville Gateway", "Mexico"),
        ("380001", 42.31, -83.07, "Detroit Ambassador Bridge", "Canada"),
        ("380201", 43.00, -82.42, "Port Huron Blue Water Bridge", "Canada"),
        ("090101", 42.91, -78.91, "Buffalo Peace Bridge", "Canada"), ("071201", 45.01, -73.45, "Champlain", "Canada"),
        ("300402", 49.00, -122.76, "Blaine Peace Arch", "Canada"),
        ("300401", 49.00, -122.74, "Blaine Pacific Highway", "Canada"),
    )
    varsom = (
        ("3003", 78.22, 15.65, "Nordenskiöld Land"), ("3010", 69.58, 20.22, "Lyngen"), ("3011", 69.65, 18.96, "Tromsø"),
        ("3014", 68.23, 14.57, "Lofoten og Vesterålen"), ("3015", 68.44, 17.43, "Ofoten"),
        ("3022", 62.60, 9.70, "Trollheimen"), ("3023", 62.57, 7.69, "Romsdal"), ("3024", 62.10, 6.60, "Sunnmøre"),
        ("3028", 61.55, 8.30, "Jotunheimen"), ("3029", 61.23, 7.10, "Indre Sogn"), ("3031", 60.63, 6.42, "Voss"),
        ("3032", 60.86, 8.55, "Hallingdal"), ("3034", 60.07, 6.55, "Hardanger"),
    )
    slf_regions = (
        ("ch-1222", 46.455, 7.291, "Gstaad"), ("ch-1242", 46.635, 8.000, "Grindelwald"),
        ("ch-2122", 46.834, 8.432, "Engelberg"), ("ch-2223", 46.642, 8.553, "Northern Urseren"),
        ("ch-4115", 46.132, 7.225, "Martigny - Verbier"), ("ch-4222", 46.058, 7.732, "Zermatt"),
        ("ch-4223", 46.101, 7.938, "Saas Fee"), ("ch-5123", 46.762, 9.854, "Davos"),
        ("ch-5124", 46.822, 9.159, "Flims"), ("ch-6111", 46.487, 8.533, "Val Bedretto"),
        ("ch-7114", 46.520, 9.824, "St. Moritz"), ("ch-7121", 46.917, 10.361, "Samnaun"),
    )
    imis = (
        ("aro2", 46.0288, 7.4459, "Les Fontanesses"), ("ber2", 46.4206, 10.0292, "Motta Bianca"),
        ("dav2", 46.6989, 9.8194, "Bärentälli"), ("eng2", 46.9928, 9.1894, "Fitteren"),
        ("gor2", 45.9872, 7.7836, "Gornergratsee"), ("klo2", 46.9091, 9.8739, "Madrisa"),
        ("lau2", 46.4260, 7.3799, "Trüttlisbergpass"), ("saa2", 46.1718, 7.8794, "Seetal"),
        ("sim2", 46.4675, 8.9808, "Piano del Simano"), ("tit2", 46.7860, 8.4095, "Titlisboden"),
        ("wfj2", 46.8296, 9.8093, "Weissfluhjoch"), ("zer2", 46.0422, 7.7274, "Triftchumme"),
    )

    def point(device_id: str, layer: str, capability: str, lat: float, lon: float, label: str, place: str) -> None:
        STATION_CATALOG[device_id] = {
            "layer": layer, "capability": capability, "kind": "point", "mode": "live",
            "label": label, "place": place, "lat": lat, "lon": lon, "max_ttl_s": 300,
        }

    for slug, lat, lon, name in fuel:
        point(f"fr-fuel-{slug}", "fuel_price", "gaia.fuel.price.read@v1", lat, lon,
              f"Pump prices · {name}", f"{name}, France")
    for code, lat, lon, name in airports:
        point(f"faa-status-{code.lower()}", "airport_status", "gaia.airport.status.read@v1", lat, lon,
              f"FAA · {code} {name}", f"{name} airport, United States")
    for port, lat, lon, name, across in crossings:
        point(f"cbp-wait-{port}", "border_wait", "gaia.border.wait.read@v1", lat, lon,
              f"CBP · {name}", f"{name}, United States–{across} border")
    # CBSA Canada-bound crossings — coordinates mirror gaia/devices/live_travel.py CBSA_CROSSINGS.
    cbsa = (
        ("peace-bridge", 42.91, -78.91, "Peace Bridge"),
        ("ambassador", 42.31, -83.07, "Ambassador Bridge"),
        ("blue-water-bridge", 43.00, -82.42, "Blue Water Bridge"),
        ("rainbow-bridge", 43.09, -79.07, "Rainbow Bridge"),
        ("queenston-lewiston", 43.15, -79.05, "Queenston-Lewiston Bridge"),
        ("gordie-howe", 42.30, -83.09, "Gordie Howe International Bridge"),
        ("windsor-tunnel", 42.32, -83.04, "Windsor and Detroit Tunnel"),
        ("thousand-islands", 44.34, -76.01, "Thousand Islands Bridge"),
        ("cornwall", 45.01, -74.72, "Cornwall Traffic Office"),
        ("sault-ste-marie", 46.51, -84.35, "Sault Ste. Marie"),
        ("emerson", 49.00, -97.24, "Emerson"),
        ("coutts", 49.00, -111.96, "Coutts"),
        ("pacific-highway", 49.00, -122.74, "Pacific Highway"),
        ("douglas", 49.00, -122.76, "Douglas"),
        ("abbotsford-huntingdon", 49.00, -122.26, "Abbotsford-Huntingdon"),
        ("boundary-bay", 49.00, -123.01, "Boundary Bay"),
    )
    for slug, lat, lon, name in cbsa:
        point(f"cbsa-wait-{slug}", "border_wait", "gaia.border.wait.read@v1", lat, lon,
              f"CBSA · {name}", f"{name}, Canada-bound border")
    for region, lat, lon, name in varsom:
        point(f"varsom-{region}", "avalanche", "gaia.avalanche.read@v1", lat, lon,
              f"Varsom · {name}", f"{name}, Norway")
    for region, lat, lon, name in slf_regions:
        point(f"slf-aval-{region}", "avalanche", "gaia.avalanche.read@v1", lat, lon,
              f"SLF · {name}", f"{name}, Switzerland")
    for code, lat, lon, name in imis:
        point(f"slf-snow-{code}", "snow", "gaia.snow.read@v1", lat, lon,
              f"SLF IMIS · {name}", f"{name}, Switzerland")
    point("dk-grid-dk1-01", "grid", "gaia.grid.read@v1", 56.15, 9.50, "Energinet · DK1", "West Denmark")
    point("dk-grid-dk2-01", "grid", "gaia.grid.read@v1", 55.68, 12.57, "Energinet · DK2", "East Denmark")


_register_travel_and_alpine_points()


def _register_open_eu_points() -> None:
    """TfL line status, ARSO/DHMZ weather, Elia load, MIMIT fuel, DWD pollen danger."""

    def point(device_id: str, layer: str, capability: str, lat: float, lon: float, label: str, place: str) -> None:
        STATION_CATALOG[device_id] = {
            "layer": layer, "capability": capability, "kind": "point", "mode": "live",
            "label": label, "place": place, "lat": lat, "lon": lon, "max_ttl_s": 300,
        }

    tfl = (
        ("bakerloo", 51.5152, -0.1419, "Oxford Circus"),
        ("central", 51.5154, -0.0910, "Bank"),
        ("circle", 51.5074, -0.1278, "Embankment"),
        ("district", 51.4945, -0.1829, "Earl's Court"),
        ("dlr", 51.5054, -0.0235, "Canary Wharf"),
        ("elizabeth", 51.5170, -0.0810, "Liverpool Street"),
        ("hammersmith-city", 51.4936, -0.2250, "Hammersmith"),
        ("jubilee", 51.5010, -0.1254, "Westminster"),
        ("liberty", 51.5810, 0.1830, "Romford"),
        ("lioness", 51.5282, -0.1337, "Euston"),
        ("metropolitan", 51.5225, -0.1631, "Baker Street"),
        ("mildmay", 51.5416, -0.0034, "Stratford"),
        ("northern", 51.5110, -0.0900, "Monument"),
        ("piccadilly", 51.5100, -0.1340, "Piccadilly Circus"),
        ("suffragette", 51.5396, 0.0810, "Barking"),
        ("tram", 51.4214, -0.2064, "Wimbledon"),
        ("victoria", 51.4965, -0.1447, "Victoria"),
        ("waterloo-city", 51.5033, -0.1147, "Waterloo"),
        ("weaver", 51.6310, 0.3300, "Shenfield"),
        ("windrush", 51.5463, -0.1036, "Highbury & Islington"),
    )
    for line_id, lat, lon, station in tfl:
        point(f"tfl-status-{line_id}", "line_status", "gaia.line.status.read@v1", lat, lon,
              f"TfL · {line_id}", f"{station}, London (TfL line status · OGL; status ≠ weather)")

    for device_id, lat, lon, place in (
        ("si-wx-ljubljana-01", 46.0658, 14.5172, "Ljubljana Bežigrad"),
        ("si-wx-maribor-01", 46.4800, 15.6869, "Maribor Edvard Rusjan Airport"),
        ("si-wx-celje-01", 46.2447, 15.2525, "Celje"),
        ("si-wx-novagorica-01", 45.8958, 13.6289, "Nova Gorica"),
        ("si-wx-novomesto-01", 45.8019, 15.1822, "Novo Mesto"),
        ("si-wx-murskasobota-01", 46.6525, 16.1961, "Murska Sobota"),
        ("si-wx-portoroz-01", 45.4756, 13.6206, "Portorož Airport"),
        ("si-wx-ratece-01", 46.4975, 13.7175, "Rateče"),
        ("si-wx-postojna-01", 45.7664, 14.1975, "Postojna"),
        ("si-wx-kocevje-01", 45.6453, 14.8542, "Kočevje"),
        ("si-wx-crnomelj-01", 45.5603, 15.1508, "Črnomelj"),
        ("si-wx-slovenjgradec-01", 46.4900, 15.1161, "Slovenj Gradec"),
    ):
        point(device_id, "weather", "gaia.weather.read@v1", lat, lon,
              f"ARSO · {place}", f"{place}, Slovenia (Source: ARSO · station obs)")

    for device_id, lat, lon, place in (
        ("hr-wx-zagreb-01", 45.822, 16.034, "Zagreb-Maksimir"),
        ("hr-wx-split-01", 43.508, 16.426, "Split-Marjan"),
        ("hr-wx-rijeka-01", 45.337, 14.443, "Rijeka"),
        ("hr-wx-osijek-01", 45.503, 18.561, "Osijek-Čepin"),
        ("hr-wx-zadar-01", 44.130, 15.206, "Zadar"),
        ("hr-wx-dubrovnik-01", 42.645, 18.085, "Dubrovnik"),
        ("hr-wx-pula-01", 44.896, 13.932, "Pula Airport"),
        ("hr-wx-varazdin-01", 46.283, 16.364, "Varaždin"),
        ("hr-wx-sisak-01", 45.499, 16.367, "Sisak"),
        ("hr-wx-karlovac-01", 45.494, 15.565, "Karlovac"),
        ("hr-wx-sibenik-01", 43.728, 15.906, "Šibenik"),
        ("hr-wx-otocac-01", 44.868, 15.227, "Otočac"),
    ):
        point(device_id, "weather", "gaia.weather.read@v1", lat, lon,
              f"DHMZ · {place}", f"{place}, Croatia (DHMZ · Open Licence HR · station obs)")

    point("elia-load-01", "grid_load", "gaia.grid.load.read@v1", 50.8503, 4.3517,
          "Elia · measured load", "Belgium (Elia ods002 · CC BY 4.0; MW load ≠ CO₂)")

    for slug, lat, lon, name in (
        ("roma", 41.9028, 12.4964, "Roma"),
        ("milano", 45.4642, 9.1900, "Milano"),
        ("napoli", 40.8518, 14.2681, "Napoli"),
        ("torino", 45.0703, 7.6869, "Torino"),
        ("palermo", 38.1157, 13.3615, "Palermo"),
        ("genova", 44.4056, 8.9463, "Genova"),
        ("bologna", 44.4949, 11.3426, "Bologna"),
        ("firenze", 43.7696, 11.2558, "Firenze"),
        ("bari", 41.1171, 16.8719, "Bari"),
        ("venezia", 45.4408, 12.3155, "Venezia"),
        ("verona", 45.4384, 10.9916, "Verona"),
        ("catania", 37.5079, 15.0830, "Catania"),
    ):
        point(f"it-fuel-{slug}", "fuel_price", "gaia.fuel.price.read@v1", lat, lon,
              f"Pump prices · {name}", f"{name}, Italy (MIMIT daily extract · IODL 2.0)")

    for key, lat, lon, name in (
        ("11", 54.70, 8.70, "Inseln und Marschen"),
        ("12", 54.00, 9.70, "Geest, Schleswig-Holstein und Hamburg"),
        ("20", 53.80, 12.40, "Mecklenburg-Vorpommern"),
        ("31", 53.10, 8.20, "Westl. Niedersachsen/Bremen"),
        ("32", 52.60, 10.00, "Östl. Niedersachsen"),
        ("41", 51.40, 6.80, "Rhein.-Westfäl. Tiefland"),
        ("42", 52.00, 8.70, "Ostwestfalen"),
        ("43", 51.20, 8.00, "Mittelgebirge NRW"),
        ("50", 52.50, 13.40, "Brandenburg und Berlin"),
        ("61", 52.00, 11.60, "Tiefland Sachsen-Anhalt"),
        ("62", 51.80, 10.60, "Harz"),
        ("71", 51.00, 11.00, "Tiefland Thüringen"),
        ("72", 50.60, 10.80, "Mittelgebirge Thüringen"),
        ("81", 51.30, 13.00, "Tiefland Sachsen"),
        ("82", 50.60, 13.00, "Mittelgebirge Sachsen"),
        ("91", 51.30, 9.50, "Nordhessen und hess. Mittelgebirge"),
        ("92", 50.10, 8.70, "Rhein-Main"),
        ("101", 49.50, 8.30, "Rhein, Pfalz, Nahe und Mosel"),
        ("102", 50.00, 7.30, "Mittelgebirgsbereich Rheinland-Pfalz"),
        ("103", 49.30, 6.90, "Saarland"),
        ("111", 48.80, 8.20, "Oberrhein und unteres Neckartal"),
        ("112", 49.00, 9.80, "Hohenlohe/mittlerer Neckar/Oberschwaben"),
        ("113", 48.00, 8.30, "Mittelgebirge Baden-Württemberg"),
        ("121", 47.80, 11.00, "Allgäu/Oberbayern/Bay. Wald"),
        ("122", 48.80, 12.00, "Donauniederungen"),
        ("123", 49.30, 11.50, "Bayern nördlich der Donau"),
        ("124", 49.80, 10.00, "Mainfranken"),
    ):
        point(f"dwd-pollen-{key}", "pollen_danger", "gaia.pollen.danger.read@v1", lat, lon,
              f"DWD pollen · {name}", f"{name}, Germany (DWD danger index 0–3 · CC BY 4.0; index ≠ grains)")


_register_open_eu_points()


for _did, _layer, _cap, _lat, _lon, _label, _place, _ttl in (
    ("ndw-ev-charging-01", "ev_charging", "ev.charging", 52.09, 5.12, "NDW DOT-NL", "Netherlands", 60),
    ("bc-wildfire-01", "wildfire_perimeters", "fire.perimeters", 53.7, -126.6,
     "BC Wildfire Service", "British Columbia, Canada", 300),
    ("nifc-wfigs-01", "wildfire_incidents", "fire.incident", 39.8, -98.5,
     "NIFC WFIGS current incidents", "United States", 300),
    ("geonet-volcano-01", "volcano", "volcano", -38.0, 176.0, "GeoNet volcanoes", "New Zealand", 300),
    ("noaa-spc-storm-reports-01", "storm_reports", "storm.reports", 38.0, -97.0,
     "NOAA SPC Local Storm Reports", "United States", 300),
    ("noaa-vaac-ash-01", "volcanic_ash", "volcanic.ash", 14.47, -90.88,
     "NOAA Washington VAAC", "Americas and Caribbean", 300),
    ("dea-hotspots-01", "fire_hotspots", "fire.hotspots", -24.0, 134.0,
     "Digital Earth Australia Hotspots", "Australia", 300),
):
    STATION_CATALOG[_did] = {
        "layer": _layer, "label": _label, "capability": f"gaia.{_cap}.read@v1",
        "lat": _lat, "lon": _lon, "place": _place, "kind": "region", "mode": "live", "max_ttl_s": _ttl,
    }

for _code, _lat, _lon, _name in (
    ("pbe", 46.950342, 7.424661, "Bern"), ("pbs", 47.5618, 7.583931, "Basel"),
    ("pbu", 47.173267, 9.472614, "Buchs (SG)"), ("pcf", 47.113514, 6.832, "La Chaux-de-Fonds"),
    ("pds", 46.829092, 9.855489, "Davos / Wolfgang"), ("pge", 46.191969, 6.147544, "Genève"),
    ("plo", 46.172547, 8.787389, "Locarno / Monti"), ("pls", 46.524103, 6.644825, "Lausanne"),
    ("plu", 46.004231, 8.960631, "Lugano"), ("plz", 47.057678, 8.296803, "Luzern"),
    ("pmu", 47.630206, 9.236878, "Münsterlingen"), ("pne", 47.000269, 6.949828, "Neuchâtel"),
    ("ppy", 46.813403, 6.942939, "Payerne"), ("psn", 46.235403, 7.384606, "Sion"),
    ("pzh", 47.378225, 8.565644, "Zürich"),
):
    STATION_CATALOG[f"ch-pollen-{_code}"] = {
        "layer": "pollen", "label": f"MeteoSwiss pollen · {_name}", "capability": "gaia.pollen.read@v1",
        "lat": _lat, "lon": _lon, "place": f"{_name}, Switzerland", "kind": "point", "mode": "live",
    }

for _did, _lat, _lon, _label, _place in (
    ("ie-buoy-m2", 53.4836, -5.4302, "Marine Institute · M2", "Irish Sea"),
    ("ie-buoy-m3", 51.215956, -10.548261, "Marine Institute · M3", "Southwest of Ireland"),
    ("ie-buoy-m5", 51.690425, -6.704336, "Marine Institute · M5", "Celtic Sea"),
    ("ie-buoy-m6", 53.07482, -15.88135, "Marine Institute · M6", "North Atlantic"),
    ("au-wave-apollo-bay", -38.75393, 143.72365, "AODN · Apollo Bay", "Victoria, Australia"),
    ("au-wave-wilsons-prom", -39.54340, 146.46467, "AODN · Wilsons Promontory", "Victoria, Australia"),
    ("au-wave-wooli", -29.85698, 153.31385, "AODN · Wooli", "New South Wales, Australia"),
):
    STATION_CATALOG[_did] = {
        "layer": "marine", "label": _label, "capability": "gaia.marine.read@v1", "lat": _lat, "lon": _lon,
        "place": _place, "kind": "point", "mode": "live",
    }


LAYER_META: dict[str, dict[str, Any]] = {
    "fuel_price": {
        "color": "#fb923c", "label": "Fuel prices",
        "labels": {"en": "Fuel prices", "ru": "Цены на топливо", "es": "Precios de combustible",
                   "fr": "Prix des carburants", "zh": "燃油价格"},
    },
    "line_status": {
        "color": "#38bdf8", "label": "Line status",
        "labels": {"en": "Line status", "ru": "Статус линий", "es": "Estado de líneas",
                   "fr": "État des lignes", "zh": "线路状态"},
    },
    "grid_load": {
        "color": "#a3e635", "label": "Grid load",
        "labels": {"en": "Grid load", "ru": "Нагрузка сети", "es": "Carga de red",
                   "fr": "Charge du réseau", "zh": "电网负荷"},
    },
    "pollen_danger": {
        "color": "#facc15", "label": "Pollen danger",
        "labels": {"en": "Pollen danger", "ru": "Пыльцевая опасность", "es": "Peligro de polen",
                   "fr": "Danger pollinique", "zh": "花粉危险指数"},
    },
    "airport_status": {
        "color": "#c084fc", "label": "Airport delays",
        "labels": {"en": "Airport delays", "ru": "Задержки в аэропортах", "es": "Demoras en aeropuertos",
                   "fr": "Retards aux aéroports", "zh": "机场延误"},
    },
    "border_wait": {
        "color": "#facc15", "label": "Border waits",
        "labels": {"en": "Border waits", "ru": "Очереди на границе", "es": "Esperas en frontera",
                   "fr": "Attente aux frontières", "zh": "口岸等候"},
    },
    "avalanche": {
        "color": "#f87171", "label": "Avalanche danger",
        "labels": {"en": "Avalanche danger", "ru": "Лавинная опасность", "es": "Peligro de aludes",
                   "fr": "Danger d’avalanche", "zh": "雪崩危险"},
    },
    "ev_charging": {
        "color": "#bef264", "label": "EV charging",
        "labels": {"en": "EV charging", "ru": "Зарядки электромобилей", "es": "Recarga de vehículos eléctricos",
                   "fr": "Recharge électrique", "zh": "电动车充电"},
    },
    "wildfire_perimeters": {
        "color": "#f97316", "label": "Wildfire perimeters",
        "labels": {"en": "Wildfire perimeters", "ru": "Периметры природных пожаров",
                   "es": "Perímetros de incendios", "fr": "Périmètres des feux", "zh": "野火边界"},
    },
    "wildfire_incidents": {
        "color": "#ea580c", "label": "US wildfire incidents",
        "labels": {"en": "US wildfire incidents", "ru": "Пожары США (инциденты)",
                   "es": "Incendios EE. UU.", "fr": "Incendies USA", "zh": "美国野火事件"},
    },
    "pollen": {
        "color": "#fde047", "label": "Measured pollen",
        "labels": {"en": "Measured pollen", "ru": "Измерения пыльцы", "es": "Polen medido",
                   "fr": "Mesures du pollen", "zh": "花粉实测"},
    },
    "storm_reports": {
        "color": "#7dd3fc", "label": "Storm reports",
        "labels": {"en": "Storm reports", "ru": "Штормовые сообщения", "es": "Avisos de tormentas observadas",
                   "fr": "Signalements d’orages", "zh": "强风暴报告"},
    },
    "volcanic_ash": {
        "color": "#c4b5fd", "label": "Volcanic ash",
        "labels": {"en": "Volcanic ash", "ru": "Вулканический пепел", "es": "Ceniza volcánica",
                   "fr": "Cendres volcaniques", "zh": "火山灰"},
    },
    "fire_hotspots": {
        "color": "#fb923c", "label": "Australia thermal hotspots",
        "labels": {"en": "Australia thermal hotspots", "ru": "Тепловые точки Австралии",
                   "es": "Focos térmicos de Australia", "fr": "Points chauds d’Australie", "zh": "澳大利亚热异常点"},
    },
    "power_outages": {
        "color": "#f59e0b", "label": "Power outages",
        "labels": {"en": "Power outages", "ru": "Отключения электричества",
                   "es": "Cortes eléctricos", "fr": "Coupures de courant", "zh": "停电"},
    },
    "bridge_clearance": {
        "color": "#67e8f9", "label": "Bridge clearance",
        "labels": {"en": "Bridge clearance", "ru": "Просвет под мостами",
                   "es": "Gálibo de puentes", "fr": "Tirant d’air sous les ponts", "zh": "桥下净空"},
    },
    "ocean_drifters": {
        "color": "#06b6d4", "label": "Ocean drifters",
        "labels": {"en": "Ocean drifters", "ru": "Дрейфующие буи",
                   "es": "Boyas a la deriva", "fr": "Bouées dérivantes", "zh": "海洋漂流浮标"},
    },
    "bikeshare": {
        "color": "#a3e635", "label": "Bike share",
        "labels": {"en": "Bike share", "ru": "Велопрокат", "es": "Bicicletas compartidas",
                   "fr": "Vélos en libre-service", "zh": "共享单车"},
    },
    "ocean_obs": {
        "color": "#2dd4bf",
        "label": "Ocean observations",
        "labels": {
            "en": "Ocean observations", "ru": "Океанические наблюдения",
            "es": "Observaciones oceánicas", "fr": "Observations océaniques", "zh": "海洋观测",
        },
    },
    "smoke_forecast": {
        "color": "#c084fc",
        "label": "Smoke forecast",
        "labels": {
            "en": "Smoke forecast", "ru": "Прогноз дыма",
            "es": "Pronóstico de humo", "fr": "Prévision de fumée", "zh": "烟霾预报",
        },
    },
    "hf_absorption": {
        "color": "#f472b6",
        "label": "HF radio absorption",
        "labels": {
            "en": "HF radio absorption", "ru": "Поглощение КВ радиоволн",
            "es": "Absorción de radio HF", "fr": "Absorption radio HF", "zh": "高频无线电吸收",
        },
    },
    "weather": {
        "color": "#3dd6c6",
        "label": "Weather",
        "labels": {
            "en": "Weather", "ru": "Погода", "es": "Clima", "fr": "Météo", "zh": "天气",
        },
    },
    "air": {
        "color": "#7ec8ff",
        "label": "Air quality",
        "labels": {
            "en": "Air quality", "ru": "Воздух", "es": "Aire", "fr": "Air", "zh": "空气质量",
        },
    },
    "tide": {
        "color": "#4ea8de",
        "label": "Tide",
        "labels": {
            "en": "Tide", "ru": "Прилив", "es": "Marea", "fr": "Marée", "zh": "潮汐",
        },
    },
    "river": {
        "color": "#38bdf8",
        "label": "Rivers",
        "labels": {
            "en": "Rivers", "ru": "Реки", "es": "Ríos", "fr": "Rivières", "zh": "河流",
        },
    },
    "river_forecast": {
        "color": "#22d3ee",
        "label": "River forecasts",
        "labels": {
            "en": "River forecasts", "ru": "Прогнозы уровня рек",
            "es": "Previsión del nivel de los ríos", "fr": "Prévisions fluviales", "zh": "河流水位预报",
        },
    },
    "marine": {
        "color": "#2563eb",
        "label": "Marine",
        "labels": {
            "en": "Marine", "ru": "Море", "es": "Marino", "fr": "Marin", "zh": "海洋",
        },
    },
    "ghg": {
        "color": "#84cc16",
        "label": "Greenhouse gas",
        "labels": {
            "en": "Greenhouse gas", "ru": "Парниковые газы", "es": "GEI",
            "fr": "GES", "zh": "温室气体",
        },
    },
    "grid": {
        "color": "#c4a35a",
        "label": "Grid carbon",
        "labels": {
            "en": "Grid carbon", "ru": "Сеть (углерод)", "es": "Red (carbono)",
            "fr": "Réseau (carbone)", "zh": "电网碳强度",
        },
    },
    "quake": {
        "color": "#ff6b4a",
        "label": "Earthquakes",
        "labels": {
            "en": "Earthquakes", "ru": "Землетрясения", "es": "Sismos",
            "fr": "Séismes", "zh": "地震",
        },
    },
    "energy": {
        "color": "#e8b86d",
        "label": "Energy",
        "labels": {
            "en": "Energy", "ru": "Энергия", "es": "Energía", "fr": "Énergie", "zh": "能源",
        },
    },
    "fire": {
        "color": "#f97316",
        "label": "Wildfire",
        "labels": {
            "en": "Wildfire", "ru": "Пожары", "es": "Incendios", "fr": "Incendies", "zh": "野火",
        },
    },
    "radiation": {
        "color": "#a3e635",
        "label": "Radiation",
        "labels": {
            "en": "Radiation", "ru": "Радиация", "es": "Radiación",
            "fr": "Radiation", "zh": "辐射",
        },
    },
    "jamming": {
        "color": "#e879f9",
        "label": "GNSS jamming",
        "labels": {
            "en": "GNSS jamming", "ru": "GNSS-глушение", "es": "Interferencia GNSS",
            "fr": "Brouillage GNSS", "zh": "GNSS 干扰",
        },
    },
    "gnss": {
        "color": "#34d399",
        "label": "GNSS integrity",
        "labels": {
            "en": "GNSS integrity", "ru": "Целостность GNSS", "es": "Integridad GNSS",
            "fr": "Intégrité GNSS", "zh": "GNSS 完整性",
        },
    },
    "traffic": {
        "color": "#94a3b8",
        "label": "Edge traffic",
        "labels": {
            "en": "Edge traffic", "ru": "Трафик (edge)", "es": "Tráfico edge",
            "fr": "Trafic edge", "zh": "边缘交通",
        },
    },
    "events": {
        "color": "#f59e0b",
        "label": "Natural events",
        "labels": {
            "en": "Natural events", "ru": "Природные события", "es": "Eventos naturales",
            "fr": "Événements naturels", "zh": "自然灾害",
        },
    },
    "spacewx": {
        "color": "#818cf8",
        "label": "Space weather",
        "labels": {
            "en": "Space weather", "ru": "Космическая погода", "es": "Clima espacial",
            "fr": "Météo spatiale", "zh": "空间天气",
        },
    },
    "lightning": {
        "color": "#fde047",
        "label": "Lightning",
        "labels": {
            "en": "Lightning", "ru": "Молнии", "es": "Rayos",
            "fr": "Foudre", "zh": "闪电",
        },
    },
    "alerts": {
        "color": "#fb7185",
        "label": "Weather alerts",
        "labels": {
            "en": "Weather alerts", "ru": "Оповещения", "es": "Alertas",
            "fr": "Alertes", "zh": "天气预警",
        },
    },
    "argo": {
        "color": "#22d3ee",
        "label": "Argo floats",
        "labels": {
            "en": "Argo floats", "ru": "Арго-буи", "es": "Flotadores Argo",
            "fr": "Flotteurs Argo", "zh": "Argo 浮标",
        },
    },
    "geomag": {
        "color": "#c084fc",
        "label": "Geomagnetism",
        "labels": {
            "en": "Geomagnetism", "ru": "Геомагнетизм", "es": "Geomagnetismo",
            "fr": "Géomagnétisme", "zh": "地磁",
        },
    },
    "iot": {
        "color": "#2dd4bf",
        "label": "Edge IoT",
        "labels": {
            "en": "Edge IoT", "ru": "IoT (edge)", "es": "IoT edge",
            "fr": "IoT edge", "zh": "边缘物联网",
        },
    },
    "flood": {
        "color": "#38bdf8",
        "label": "Flood",
        "labels": {
            "en": "Flood", "ru": "Паводок", "es": "Inundación",
            "fr": "Crue", "zh": "洪水",
        },
    },
    "effis": {
        "color": "#ea580c",
        "label": "EFFIS fires",
        "labels": {
            "en": "EFFIS fires", "ru": "EFFIS пожары", "es": "Incendios EFFIS",
            "fr": "Feux EFFIS", "zh": "EFFIS 火情",
        },
    },
    "volcano": {
        "color": "#ef4444",
        "label": "Volcanoes",
        "labels": {
            "en": "Volcanoes", "ru": "Вулканы", "es": "Volcanes",
            "fr": "Volcans", "zh": "火山",
        },
    },
    "ais": {
        "color": "#0891b2",
        "label": "Public AIS",
        "labels": {
            "en": "Public AIS", "ru": "AIS (открытый)", "es": "AIS público",
            "fr": "AIS public", "zh": "公开 AIS",
        },
    },
    "tsunami": {
        "color": "#e11d48",
        "label": "Tsunami alerts",
        "labels": {
            "en": "Tsunami alerts", "ru": "Цунами", "es": "Alertas de tsunami",
            "fr": "Alertes tsunami", "zh": "海啸预警",
        },
    },
    "cyclone": {
        "color": "#7c3aed",
        "label": "Tropical cyclones",
        "labels": {
            "en": "Tropical cyclones", "ru": "Тропические циклоны",
            "es": "Ciclones tropicales", "fr": "Cyclones tropicaux", "zh": "热带气旋",
        },
    },
    "adsb": {
        "color": "#0ea5e9",
        "label": "Public ADS-B",
        "labels": {
            "en": "Public ADS-B", "ru": "ADS-B (открытый)", "es": "ADS-B público",
            "fr": "ADS-B public", "zh": "公开 ADS-B",
        },
    },
    "smoke": {
        "color": "#94a3b8",
        "label": "Smoke",
        "labels": {
            "en": "Smoke", "ru": "Дым", "es": "Humo",
            "fr": "Fumée", "zh": "烟雾",
        },
    },
    "water_quality": {
        "color": "#06b6d4",
        "label": "Water quality",
        "labels": {
            "en": "Water quality", "ru": "Качество воды", "es": "Calidad del agua",
            "fr": "Qualité de l’eau", "zh": "水质",
        },
    },
    "groundwater": {
        "color": "#0d9488",
        "label": "Groundwater",
        "labels": {
            "en": "Groundwater", "ru": "Грунтовые воды", "es": "Aguas subterráneas",
            "fr": "Eaux souterraines", "zh": "地下水",
        },
    },
    "dart": {
        "color": "#1d4ed8",
        "label": "DART gauges",
        "labels": {
            "en": "DART gauges", "ru": "Буи DART", "es": "Boyas DART",
            "fr": "Bouées DART", "zh": "DART 浮标",
        },
    },
    "precipitation": {
        "color": "#0ea5e9",
        "label": "Precipitation",
        "labels": {
            "en": "Precipitation", "ru": "Осадки", "es": "Precipitación",
            "fr": "Précipitations", "zh": "降水",
        },
    },
    "radar": {
        "color": "#22c55e",
        "label": "NEXRAD status",
        "labels": {
            "en": "NEXRAD status", "ru": "Статус NEXRAD", "es": "Estado NEXRAD",
            "fr": "État NEXRAD", "zh": "NEXRAD 状态",
        },
    },
    "atmosphere": {
        "color": "#a78bfa",
        "label": "Atmosphere",
        "labels": {
            "en": "Atmosphere", "ru": "Атмосфера", "es": "Atmósfera",
            "fr": "Atmosphère", "zh": "大气",
        },
    },
    "radnet": {
        "color": "#84cc16",
        "label": "EPA RadNet",
        "labels": {
            "en": "EPA RadNet", "ru": "EPA RadNet", "es": "EPA RadNet",
            "fr": "EPA RadNet", "zh": "EPA RadNet",
        },
    },
    "soil": {
        "color": "#a16207",
        "label": "Soil moisture",
        "labels": {
            "en": "Soil moisture", "ru": "Влажность почвы", "es": "Humedad del suelo",
            "fr": "Humidité du sol", "zh": "土壤湿度",
        },
    },
    "solar": {
        "color": "#f59e0b",
        "label": "Solar irradiation",
        "labels": {
            "en": "Solar irradiation", "ru": "Солнечная радиация", "es": "Irradiación solar",
            "fr": "Irradiation solaire", "zh": "太阳辐照度",
        },
    },
    "snow": {
        "color": "#bae6fd",
        "label": "Snowpack",
        "labels": {
            "en": "Snowpack", "ru": "Снежный покров", "es": "Manto de nieve",
            "fr": "Manteau neigeux", "zh": "积雪",
        },
    },
    "sea_ice": {
        "color": "#67e8f9",
        "label": "Sea ice",
        "labels": {
            "en": "Sea ice", "ru": "Морской лёд", "es": "Hielo marino",
            "fr": "Glace de mer", "zh": "海冰",
        },
    },
    "land_temperature": {
        "color": "#ef4444",
        "label": "Land temperature",
        "labels": {
            "en": "Land temperature", "ru": "Температура суши", "es": "Temperatura terrestre",
            "fr": "Température terrestre", "zh": "地表温度",
        },
    },
    "aviation": {
        "color": "#38bdf8",
        "label": "Aviation METAR",
        "labels": {
            "en": "Aviation METAR", "ru": "Авиа METAR", "es": "METAR aviación",
            "fr": "METAR aviation", "zh": "航空 METAR",
        },
    },
    "road": {
        "color": "#f59e0b",
        "label": "Road weather",
        "labels": {
            "en": "Road weather", "ru": "Дорожная погода", "es": "Clima vial",
            "fr": "Météo routière", "zh": "道路气象",
        },
    },
    "rail": {
        "color": "#64748b",
        "label": "Rail traffic",
        "labels": {
            "en": "Rail traffic", "ru": "Железная дорога", "es": "Tráfico ferroviario",
            "fr": "Trafic ferroviaire", "zh": "铁路交通",
        },
    },
    "drought": {
        "color": "#d97706",
        "label": "Drought",
        "labels": {
            "en": "Drought", "ru": "Засуха", "es": "Sequía",
            "fr": "Sécheresse", "zh": "干旱",
        },
    },
    "reservoir": {
        "color": "#0284c7",
        "label": "Reservoirs",
        "labels": {"en": "Reservoirs"},
    },
    "uv": {
        "color": "#facc15",
        "label": "UV forecast",
        "labels": {"en": "UV forecast"},
    },
    "road_events": {
        "color": "#fb923c", "label": "Road notices",
        "labels": {"en": "Road notices", "ru": "Дорожные сообщения", "es": "Avisos viales",
                   "fr": "Avis routiers", "zh": "道路通告"},
    },
    "aviation_hazards": {
        "color": "#a78bfa", "label": "Aviation hazard forecasts",
        "labels": {"en": "Aviation hazard forecasts", "ru": "Авиационные метеопрогнозы",
                   "es": "Pronósticos de riesgos aéreos", "fr": "Prévisions de risques aéronautiques",
                   "zh": "航空危险天气预报"},
    },
    "power_price": {
        "color": "#eab308",
        "label": "Power price",
        "labels": {
            "en": "Power price", "ru": "Цена электроэнергии", "es": "Precio de la electricidad",
            "fr": "Prix de l'électricité", "zh": "电价",
        },
    },
    "imagery": {
        "color": "#10b981",
        "label": "Satellite imagery",
        "labels": {
            "en": "Satellite imagery", "ru": "Спутниковые снимки", "es": "Imágenes satelitales",
            "fr": "Imagerie satellite", "zh": "卫星影像",
        },
    },
    "actuator": {
        "color": "#f43f5e",
        "label": "Actuators",
        "labels": {
            "en": "Actuators", "ru": "Исполнительные устройства", "es": "Actuadores",
            "fr": "Actionneurs", "zh": "执行器",
        },
    },
}


def resolve_mode(*, catalog_mode: str, source: Any, in_fleet: bool) -> tuple[str, bool]:
    """Return (mode, live). LIVE only when a provenance source string is present."""
    if source:
        return "live", True
    if in_fleet:
        # Fleet device with no source ⇒ simulator (GAIA rule).
        return "sim", False
    mode = "sim" if catalog_mode == "sim" else "live"
    return mode, False
