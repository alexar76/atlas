# ATLAS 地图图例

**语言:** [EN](../LEGEND.md) · [RU](LEGEND.ru.md) · [ES](LEGEND.es.md) · [FR](LEGEND.fr.md) · [ZH](LEGEND.zh.md)

本图例由 `atlas.stations.LAYER_META` 和 `STATION_CATALOG` 生成；请勿手工编辑。使用 `python3 scripts/atlas_legend.py --write` 重新生成。

**坐标约定：**地图上一个可见点只代表一个读数坐标。固定站点使用其官方坐标；按需网格读数使用数据源返回的源/查询网格单元。密集数据源和事件数据源按读数坐标或网格中心展开为子点；父对象不会再绘制为重复点。

颜色标识图层，不表示严重程度或传感器健康状态。部分相关图层有意共用颜色；请通过图层键和筛选器区分。LIVE/SIM 状态与可用性另行显示。

当前目录定义了 74 个图层和 1315 个已配置设备。事件和密集数据源可在运行时创建更多读数点。

完整地图还提供 **NOAA 雷达影像**。这是一层不计入数据图层总数的 NOAA/NWS MRMS 反射率栅格。下表的 `radar` 行表示 NEXRAD 站点状态。

`flood` 中的 `usgs-rtfi-01` 标出已测量且初步判断超过阈值的点位。`groundwater` 图层显示三个 USGS 试点井的水面距当地地表的深度。Hub’Eau 新增八口法国试点井，显示测量基准及 NGF 水面高程。

| 颜色 | 图层键 | 表示内容 | device_id 示例 |
|---|---|---|---|
| <span style="color:#fb923c">●</span> `#fb923c` | `fuel_price` | 燃油价格 | `it-fuel-roma`, `fr-fuel-paris`, `fr-fuel-lyon`, `fr-fuel-marseille` +20 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `line_status` | 线路状态 | `tfl-status-bakerloo`, `tfl-status-central`, `tfl-status-circle`, `tfl-status-district` +16 |
| <span style="color:#a3e635">●</span> `#a3e635` | `grid_load` | 电网负荷 | `elia-load-01` |
| <span style="color:#facc15">●</span> `#facc15` | `pollen_danger` | 花粉危险指数 | `dwd-pollen-11`, `dwd-pollen-12`, `dwd-pollen-20`, `dwd-pollen-31` +23 |
| <span style="color:#c084fc">●</span> `#c084fc` | `airport_status` | 机场延误 | `faa-status-atl`, `faa-status-aus`, `faa-status-bna`, `faa-status-bos` +26 |
| <span style="color:#facc15">●</span> `#facc15` | `border_wait` | 口岸等候 | `cbsa-wait-peace-bridge`, `cbp-wait-250401`, `cbp-wait-250601`, `cbp-wait-250302` +26 |
| <span style="color:#f87171">●</span> `#f87171` | `avalanche` | 雪崩危险 | `varsom-3003`, `varsom-3010`, `varsom-3011`, `varsom-3014` +21 |
| <span style="color:#bef264">●</span> `#bef264` | `ev_charging` | 电动车充电 | `ndw-ev-charging-01` |
| <span style="color:#f97316">●</span> `#f97316` | `wildfire_perimeters` | 野火边界 | `bc-wildfire-01` |
| <span style="color:#ea580c">●</span> `#ea580c` | `wildfire_incidents` | 美国野火事件 | `nifc-wfigs-01` |
| <span style="color:#fde047">●</span> `#fde047` | `pollen` | 花粉实测 | `ch-pollen-pbe`, `ch-pollen-pbs`, `ch-pollen-pbu`, `ch-pollen-pcf` +11 |
| <span style="color:#7dd3fc">●</span> `#7dd3fc` | `storm_reports` | 强风暴报告 | `noaa-spc-storm-reports-01` |
| <span style="color:#c4b5fd">●</span> `#c4b5fd` | `volcanic_ash` | 火山灰 | `noaa-vaac-ash-01` |
| <span style="color:#fb923c">●</span> `#fb923c` | `fire_hotspots` | 澳大利亚热异常点 | `dea-hotspots-01` |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `power_outages` | 停电 | `ukpn-live-faults-01` |
| <span style="color:#67e8f9">●</span> `#67e8f9` | `bridge_clearance` | 桥下净空 | `noaa-airgap-8726371`, `noaa-airgap-8545556`, `noaa-airgap-8575432` |
| <span style="color:#06b6d4">●</span> `#06b6d4` | `ocean_drifters` | 海洋漂流浮标 | `aoml-drifters-01` |
| <span style="color:#a3e635">●</span> `#a3e635` | `bikeshare` | 共享单车 | `toronto-bikeshare-01` |
| <span style="color:#2dd4bf">●</span> `#2dd4bf` | `ocean_obs` | 海洋观测 | `smhi-ocean-flinten16-8m`, `smhi-ocean-flinten16-2m`, `smhi-ocean-flinten7-8m`, `smhi-ocean-kalmar2-0m` |
| <span style="color:#c084fc">●</span> `#c084fc` | `smoke_forecast` | 烟霾预报 | `eccc-smoke-seattle`, `eccc-smoke-toronto`, `eccc-smoke-calgary` |
| <span style="color:#f472b6">●</span> `#f472b6` | `hf_absorption` | 高频无线电吸收 | `swpc-drap-01` |
| <span style="color:#3dd6c6">●</span> `#3dd6c6` | `weather` | 天气 | `at-wx-wien-01`, `lt-wx-vilnius-01`, `lv-wx-riga-01`, `jp-wx-tokyo-01`, `cz-wx-praha-01`, `kr-wx-seoul-01` +289 |
| <span style="color:#7ec8ff">●</span> `#7ec8ff` | `air` | 空气质量 | `pl-aq-warsaw-01`, `de-aq-berlin-01`, `hk-aqhi-centralwestern-01`, `sg-psi-central-01` +175 |
| <span style="color:#4ea8de">●</span> `#4ea8de` | `tide` | 潮汐 | `kartverket-tide-bgo`, `geonet-coastal-auct`, `ea-tide-e70039`, `uhslc-01` +29 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `river` | 河流 | `arso-river-1060`, `chmi-river-042000`, `lt-hydro-kaunas-01`, `lv-hydro-riga-01`, `ie-river-athlone-01` +181 |
| <span style="color:#22d3ee">●</span> `#22d3ee` | `river_forecast` | 河流水位预报 | `nwps-pttp1`, `nwps-rmdv2`, `nwps-vckm6`, `nwps-dlrt2` |
| <span style="color:#2563eb">●</span> `#2563eb` | `marine` | 海洋 | `ie-buoy-m2`, `au-wave-apollo-bay`, `fmi-marine-103976`, `cdip-pointreyes-01`, `ndbc-01`, `om-marine-01` +31 |
| <span style="color:#84cc16">●</span> `#84cc16` | `ghg` | 温室气体 | `icos-htm-01`, `icos-zsf-01`, `icos-lin-01` |
| <span style="color:#c4a35a">●</span> `#c4a35a` | `grid` | 电网碳强度 | `dk-grid-dk1-01`, `rte-grid-01`, `uk-grid-01`, `eia-01` +1 |
| <span style="color:#ff6b4a">●</span> `#ff6b4a` | `quake` | 地震 | `jma-quake-01`, `usgs-quake-01`, `emsc-01`, `geonet-01` +2 |
| <span style="color:#e8b86d">●</span> `#e8b86d` | `energy` | 能源 | `em-01` |
| <span style="color:#f97316">●</span> `#f97316` | `fire` | 野火 | `firms-fire-01` |
| <span style="color:#a3e635">●</span> `#a3e635` | `radiation` | 辐射 | `bfs-odl-01`, `safecast-01`, `safecast-tokyo`, `safecast-sf` +11 |
| <span style="color:#e879f9">●</span> `#e879f9` | `jamming` | GNSS 干扰 | `cybernews-jam-01` |
| <span style="color:#34d399">●</span> `#34d399` | `gnss` | GNSS 完整性 | `gnss-euref-01`, `gnss-ga-01` |
| <span style="color:#94a3b8">●</span> `#94a3b8` | `traffic` | 边缘交通 | `feeder-adsb-01`, `feeder-ais-01` |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `events` | 自然灾害 | `eonet-01` |
| <span style="color:#818cf8">●</span> `#818cf8` | `spacewx` | 空间天气 | `swpc-01`, `swpc-solarwind-01`, `swpc-xray-01`, `donki-01` |
| <span style="color:#fde047">●</span> `#fde047` | `lightning` | 闪电 | `glm-01` |
| <span style="color:#fb7185">●</span> `#fb7185` | `alerts` | 天气预警 | `nws-alerts-01`, `naad-01` |
| <span style="color:#22d3ee">●</span> `#22d3ee` | `argo` | Argo 浮标 | `argo-01` |
| <span style="color:#c084fc">●</span> `#c084fc` | `geomag` | 地磁 | `usgs-geomag-01`, `usgs-geomag-brw`, `usgs-geomag-bsl`, `usgs-geomag-cmo` +10 |
| <span style="color:#2dd4bf">●</span> `#2dd4bf` | `iot` | 边缘物联网 | `feeder-iot-01` |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `flood` | 洪水 | `vic-meuse-01`, `gfm-flood-01`, `nws-flood-01`, `ea-flood-01` +19 |
| <span style="color:#ea580c">●</span> `#ea580c` | `effis` | EFFIS 火情 | `effis-01` |
| <span style="color:#ef4444">●</span> `#ef4444` | `volcano` | 火山 | `geonet-volcano-01`, `usgs-volcano-01` |
| <span style="color:#0891b2">●</span> `#0891b2` | `ais` | 公开 AIS | `fintraffic-ais-01`, `kystverket-ais-01` |
| <span style="color:#e11d48">●</span> `#e11d48` | `tsunami` | 海啸预警 | `nws-tsunami-01`, `ptwc-01` |
| <span style="color:#7c3aed">●</span> `#7c3aed` | `cyclone` | 热带气旋 | `jma-typhoon-01`, `nhc-cyclone-01` |
| <span style="color:#0ea5e9">●</span> `#0ea5e9` | `adsb` | 公开 ADS-B | `adsb-lol-01` |
| <span style="color:#94a3b8">●</span> `#94a3b8` | `smoke` | 烟雾 | `hms-smoke-01` |
| <span style="color:#06b6d4">●</span> `#06b6d4` | `water_quality` | 水质 | `usgs-wq-01` |
| <span style="color:#0d9488">●</span> `#0d9488` | `groundwater` | 地下水 | `usgs-groundwater-01`, `hubeau-groundwater-01` |
| <span style="color:#1d4ed8">●</span> `#1d4ed8` | `dart` | DART 浮标 | `dart-21414`, `dart-21415`, `dart-21416`, `dart-21418` +39 |
| <span style="color:#0ea5e9">●</span> `#0ea5e9` | `precipitation` | 降水 | `imerg-01` |
| <span style="color:#22c55e">●</span> `#22c55e` | `radar` | NEXRAD 状态 | `nexrad-status-01` |
| <span style="color:#a78bfa">●</span> `#a78bfa` | `atmosphere` | 大气 | `cams-ottawa`, `cams-berlin`, `cams-delhi`, `cams-tokyo` +2 |
| <span style="color:#84cc16">●</span> `#84cc16` | `radnet` | EPA RadNet | `radnet-ak-anchorage`, `radnet-ak-fairbanks`, `radnet-ak-juneau`, `radnet-birmingham` +136 |
| <span style="color:#a16207">●</span> `#a16207` | `soil` | 土壤湿度 | `soil-ottawa`, `soil-berlin`, `soil-delhi`, `soil-tokyo` +2 |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `solar` | 太阳辐照度 | `solar-ottawa`, `solar-berlin`, `solar-delhi`, `solar-tokyo` +2 |
| <span style="color:#bae6fd">●</span> `#bae6fd` | `snow` | 积雪 | `slf-snow-aro2`, `snotel-335`, `snow-rainier`, `snow-tahoe` +16 |
| <span style="color:#67e8f9">●</span> `#67e8f9` | `sea_ice` | 海冰 | `nsidc-ice-01` |
| <span style="color:#ef4444">●</span> `#ef4444` | `land_temperature` | 地表温度 | `lst-ottawa`, `lst-berlin`, `lst-delhi`, `lst-tokyo` +2 |
| <span style="color:#38bdf8">●</span> `#38bdf8` | `aviation` | 航空 METAR | `metar-kjfk-01`, `metar-klga-01`, `metar-kbos-01`, `metar-kord-01` +10 |
| <span style="color:#f59e0b">●</span> `#f59e0b` | `road` | 道路气象 | `fintraffic-road-01`, `trafikverket-road-01` |
| <span style="color:#64748b">●</span> `#64748b` | `rail` | 铁路交通 | `entur-rail-vyg-01`, `fintraffic-rail-01` |
| <span style="color:#d97706">●</span> `#d97706` | `drought` | 干旱 | `usdm-01` |
| <span style="color:#0284c7">●</span> `#0284c7` | `reservoir` | Reservoirs | `usbr-mead-01`, `usace-keys-01`, `usace-pine-01`, `usace-deni-01` +10 |
| <span style="color:#facc15">●</span> `#facc15` | `uv` | UV forecast | `epa-uv-01` |
| <span style="color:#fb923c">●</span> `#fb923c` | `road_events` | 道路通告 | `toronto-road-restrictions-01`, `ndw-road-srti-01`, `fintraffic-road-announcements-01`, `autobahn-road-warnings-01` +2 |
| <span style="color:#a78bfa">●</span> `#a78bfa` | `aviation_hazards` | 航空危险天气预报 | `awc-gairmet-01` |
| <span style="color:#eab308">●</span> `#eab308` | `power_price` | 电价 | `smard-price-de-lu`, `smard-price-at`, `smard-price-be`, `smard-price-no2` +11 |
| <span style="color:#10b981">●</span> `#10b981` | `imagery` | 卫星影像 | `s2-tempelhof`, `s2-wannsee`, `s2-grandcanyon`, `s2-amazon` +1 |
| <span style="color:#f43f5e">●</span> `#f43f5e` | `actuator` | 执行器 | `plug-sim-01` |
