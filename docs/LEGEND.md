# ATLAS map legend

**Languages:** [EN](LEGEND.md) · [RU](i18n/LEGEND.ru.md) · [ES](i18n/LEGEND.es.md) · [FR](i18n/LEGEND.fr.md) · [ZH](i18n/LEGEND.zh.md)

This legend is generated from `atlas.stations.LAYER_META` and `STATION_CATALOG`; do not edit it by hand. Regenerate it with `python3 scripts/atlas_legend.py --write`.

**Coordinate contract:** one visible map point is one reading coordinate. A fixed station uses its official anchor; an on-demand grid read uses the returned source/query cell. Dense and event feeds are expanded into child points at the reading coordinate or cell centre; their parent object is not plotted as a duplicate point.

Colour identifies the layer, not severity or sensor health. Some related layers intentionally share a colour; use the layer key and filter to distinguish them. LIVE/SIM state and availability are shown separately.

The catalog currently defines 74 layers and 1315 configured devices. Event and dense feeds may create additional reading points at runtime.

The full map also offers **NOAA radar imagery**, a NOAA/NWS MRMS reflectivity raster outside the data-layer count. The `radar` row below represents NEXRAD station status.

In `flood`, `usgs-rtfi-01` identifies surveyed locations with preliminary threshold exceedances. The `groundwater` layer shows depth below local land surface at three USGS pilot wells. Hub’Eau adds eight French pilot wells with their own measuring references and NGF elevations.

| Colour | Layer key | Meaning | Example device IDs |
|---|---|---|---|
| <span style="color:#fb923c">●</span> `#fb923c` | `fuel_price` | Fuel prices | `it-fuel-roma`, `fr-fuel-paris`, `fr-fuel-lyon`, `fr-fuel-marseille` +20 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `line_status` | Line status | `tfl-status-bakerloo`, `tfl-status-central`, `tfl-status-circle`, `tfl-status-district` +16 |
| <span style="color:#a3e635">●</span> `#a3e635` | `grid_load` | Grid load | `elia-load-01` |
| <span style="color:#facc15">●</span> `#facc15` | `pollen_danger` | Pollen danger | `dwd-pollen-11`, `dwd-pollen-12`, `dwd-pollen-20`, `dwd-pollen-31` +23 |
| <span style="color:#c084fc">●</span> `#c084fc` | `airport_status` | Airport delays | `faa-status-atl`, `faa-status-aus`, `faa-status-bna`, `faa-status-bos` +26 |
| <span style="color:#facc15">●</span> `#facc15` | `border_wait` | Border waits | `cbsa-wait-peace-bridge`, `cbp-wait-250401`, `cbp-wait-250601`, `cbp-wait-250302` +26 |
| <span style="color:#f87171">●</span> `#f87171` | `avalanche` | Avalanche danger | `varsom-3003`, `varsom-3010`, `varsom-3011`, `varsom-3014` +21 |
| <span style="color:#bef264">●</span> `#bef264` | `ev_charging` | EV charging | `ndw-ev-charging-01` |
| <span style="color:#f97316">●</span> `#f97316` | `wildfire_perimeters` | Wildfire perimeters | `bc-wildfire-01` |
| <span style="color:#ea580c">●</span> `#ea580c` | `wildfire_incidents` | US wildfire incidents | `nifc-wfigs-01` |
| <span style="color:#fde047">●</span> `#fde047` | `pollen` | Measured pollen | `ch-pollen-pbe`, `ch-pollen-pbs`, `ch-pollen-pbu`, `ch-pollen-pcf` +11 |
| <span style="color:#7dd3fc">●</span> `#7dd3fc` | `storm_reports` | Storm reports | `noaa-spc-storm-reports-01` |
| <span style="color:#c4b5fd">●</span> `#c4b5fd` | `volcanic_ash` | Volcanic ash | `noaa-vaac-ash-01` |
| <span style="color:#fb923c">●</span> `#fb923c` | `fire_hotspots` | Australia thermal hotspots | `dea-hotspots-01` |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `power_outages` | Power outages | `ukpn-live-faults-01` |
| <span style="color:#67e8f9">●</span> `#67e8f9` | `bridge_clearance` | Bridge clearance | `noaa-airgap-8726371`, `noaa-airgap-8545556`, `noaa-airgap-8575432` |
| <span style="color:#06b6d4">●</span> `#06b6d4` | `ocean_drifters` | Ocean drifters | `aoml-drifters-01` |
| <span style="color:#a3e635">●</span> `#a3e635` | `bikeshare` | Bike share | `toronto-bikeshare-01` |
| <span style="color:#2dd4bf">●</span> `#2dd4bf` | `ocean_obs` | Ocean observations | `smhi-ocean-flinten16-8m`, `smhi-ocean-flinten16-2m`, `smhi-ocean-flinten7-8m`, `smhi-ocean-kalmar2-0m` |
| <span style="color:#c084fc">●</span> `#c084fc` | `smoke_forecast` | Smoke forecast | `eccc-smoke-seattle`, `eccc-smoke-toronto`, `eccc-smoke-calgary` |
| <span style="color:#f472b6">●</span> `#f472b6` | `hf_absorption` | HF radio absorption | `swpc-drap-01` |
| <span style="color:#3dd6c6">●</span> `#3dd6c6` | `weather` | Weather | `at-wx-wien-01`, `lt-wx-vilnius-01`, `lv-wx-riga-01`, `jp-wx-tokyo-01`, `cz-wx-praha-01`, `kr-wx-seoul-01` +289 |
| <span style="color:#7ec8ff">●</span> `#7ec8ff` | `air` | Air quality | `pl-aq-warsaw-01`, `de-aq-berlin-01`, `hk-aqhi-centralwestern-01`, `sg-psi-central-01` +175 |
| <span style="color:#4ea8de">●</span> `#4ea8de` | `tide` | Tide | `kartverket-tide-bgo`, `geonet-coastal-auct`, `ea-tide-e70039`, `uhslc-01` +29 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `river` | Rivers | `arso-river-1060`, `chmi-river-042000`, `lt-hydro-kaunas-01`, `lv-hydro-riga-01`, `ie-river-athlone-01` +181 |
| <span style="color:#22d3ee">●</span> `#22d3ee` | `river_forecast` | River forecasts | `nwps-pttp1`, `nwps-rmdv2`, `nwps-vckm6`, `nwps-dlrt2` |
| <span style="color:#2563eb">●</span> `#2563eb` | `marine` | Marine | `ie-buoy-m2`, `au-wave-apollo-bay`, `fmi-marine-103976`, `cdip-pointreyes-01`, `ndbc-01`, `om-marine-01` +31 |
| <span style="color:#84cc16">●</span> `#84cc16` | `ghg` | Greenhouse gas | `icos-htm-01`, `icos-zsf-01`, `icos-lin-01` |
| <span style="color:#c4a35a">●</span> `#c4a35a` | `grid` | Grid carbon | `dk-grid-dk1-01`, `rte-grid-01`, `uk-grid-01`, `eia-01` +1 |
| <span style="color:#ff6b4a">●</span> `#ff6b4a` | `quake` | Earthquakes | `jma-quake-01`, `usgs-quake-01`, `emsc-01`, `geonet-01` +2 |
| <span style="color:#e8b86d">●</span> `#e8b86d` | `energy` | Energy | `em-01` |
| <span style="color:#f97316">●</span> `#f97316` | `fire` | Wildfire | `firms-fire-01` |
| <span style="color:#a3e635">●</span> `#a3e635` | `radiation` | Radiation | `bfs-odl-01`, `safecast-01`, `safecast-tokyo`, `safecast-sf` +11 |
| <span style="color:#e879f9">●</span> `#e879f9` | `jamming` | GNSS jamming | `cybernews-jam-01` |
| <span style="color:#34d399">●</span> `#34d399` | `gnss` | GNSS integrity | `gnss-euref-01`, `gnss-ga-01` |
| <span style="color:#94a3b8">●</span> `#94a3b8` | `traffic` | Edge traffic | `feeder-adsb-01`, `feeder-ais-01` |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `events` | Natural events | `eonet-01` |
| <span style="color:#818cf8">●</span> `#818cf8` | `spacewx` | Space weather | `swpc-01`, `swpc-solarwind-01`, `swpc-xray-01`, `donki-01` |
| <span style="color:#fde047">●</span> `#fde047` | `lightning` | Lightning | `glm-01` |
| <span style="color:#fb7185">●</span> `#fb7185` | `alerts` | Weather alerts | `nws-alerts-01`, `naad-01` |
| <span style="color:#22d3ee">●</span> `#22d3ee` | `argo` | Argo floats | `argo-01` |
| <span style="color:#c084fc">●</span> `#c084fc` | `geomag` | Geomagnetism | `usgs-geomag-01`, `usgs-geomag-brw`, `usgs-geomag-bsl`, `usgs-geomag-cmo` +10 |
| <span style="color:#2dd4bf">●</span> `#2dd4bf` | `iot` | Edge IoT | `feeder-iot-01` |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `flood` | Flood | `vic-meuse-01`, `gfm-flood-01`, `nws-flood-01`, `ea-flood-01` +19 |
| <span style="color:#ea580c">●</span> `#ea580c` | `effis` | EFFIS fires | `effis-01` |
| <span style="color:#ef4444">●</span> `#ef4444` | `volcano` | Volcanoes | `geonet-volcano-01`, `usgs-volcano-01` |
| <span style="color:#0891b2">●</span> `#0891b2` | `ais` | Public AIS | `fintraffic-ais-01`, `kystverket-ais-01` |
| <span style="color:#e11d48">●</span> `#e11d48` | `tsunami` | Tsunami alerts | `nws-tsunami-01`, `ptwc-01` |
| <span style="color:#7c3aed">●</span> `#7c3aed` | `cyclone` | Tropical cyclones | `jma-typhoon-01`, `nhc-cyclone-01` |
| <span style="color:#0ea5e9">●</span> `#0ea5e9` | `adsb` | Public ADS-B | `adsb-lol-01` |
| <span style="color:#94a3b8">●</span> `#94a3b8` | `smoke` | Smoke | `hms-smoke-01` |
| <span style="color:#06b6d4">●</span> `#06b6d4` | `water_quality` | Water quality | `usgs-wq-01` |
| <span style="color:#0d9488">●</span> `#0d9488` | `groundwater` | Groundwater | `usgs-groundwater-01`, `hubeau-groundwater-01` |
| <span style="color:#1d4ed8">●</span> `#1d4ed8` | `dart` | DART gauges | `dart-21414`, `dart-21415`, `dart-21416`, `dart-21418` +39 |
| <span style="color:#0ea5e9">●</span> `#0ea5e9` | `precipitation` | Precipitation | `imerg-01` |
| <span style="color:#22c55e">●</span> `#22c55e` | `radar` | NEXRAD status | `nexrad-status-01` |
| <span style="color:#a78bfa">●</span> `#a78bfa` | `atmosphere` | Atmosphere | `cams-ottawa`, `cams-berlin`, `cams-delhi`, `cams-tokyo` +2 |
| <span style="color:#84cc16">●</span> `#84cc16` | `radnet` | EPA RadNet | `radnet-ak-anchorage`, `radnet-ak-fairbanks`, `radnet-ak-juneau`, `radnet-birmingham` +136 |
| <span style="color:#a16207">●</span> `#a16207` | `soil` | Soil moisture | `soil-ottawa`, `soil-berlin`, `soil-delhi`, `soil-tokyo` +2 |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `solar` | Solar irradiation | `solar-ottawa`, `solar-berlin`, `solar-delhi`, `solar-tokyo` +2 |
| <span style="color:#bae6fd">●</span> `#bae6fd` | `snow` | Snowpack | `slf-snow-aro2`, `snotel-335`, `snow-rainier`, `snow-tahoe` +16 |
| <span style="color:#67e8f9">●</span> `#67e8f9` | `sea_ice` | Sea ice | `nsidc-ice-01` |
| <span style="color:#ef4444">●</span> `#ef4444` | `land_temperature` | Land temperature | `lst-ottawa`, `lst-berlin`, `lst-delhi`, `lst-tokyo` +2 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `aviation` | Aviation METAR | `metar-kjfk-01`, `metar-klga-01`, `metar-kbos-01`, `metar-kord-01` +10 |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `road` | Road weather | `fintraffic-road-01`, `trafikverket-road-01` |
| <span style="color:#64748b">●</span> `#64748b` | `rail` | Rail traffic | `entur-rail-vyg-01`, `fintraffic-rail-01` |
| <span style="color:#d97706">●</span> `#d97706` | `drought` | Drought | `usdm-01` |
| <span style="color:#0284c7">●</span> `#0284c7` | `reservoir` | Reservoirs | `usbr-mead-01`, `usace-keys-01`, `usace-pine-01`, `usace-deni-01` +10 |
| <span style="color:#facc15">●</span> `#facc15` | `uv` | UV forecast | `epa-uv-01` |
| <span style="color:#fb923c">●</span> `#fb923c` | `road_events` | Road notices | `toronto-road-restrictions-01`, `ndw-road-srti-01`, `fintraffic-road-announcements-01`, `autobahn-road-warnings-01` +2 |
| <span style="color:#a78bfa">●</span> `#a78bfa` | `aviation_hazards` | Aviation hazard forecasts | `awc-gairmet-01` |
| <span style="color:#eab308">●</span> `#eab308` | `power_price` | Power price | `smard-price-de-lu`, `smard-price-at`, `smard-price-be`, `smard-price-no2` +11 |
| <span style="color:#10b981">●</span> `#10b981` | `imagery` | Satellite imagery | `s2-tempelhof`, `s2-wannsee`, `s2-grandcanyon`, `s2-amazon` +1 |
| <span style="color:#f43f5e">●</span> `#f43f5e` | `actuator` | Actuators | `plug-sim-01` |
