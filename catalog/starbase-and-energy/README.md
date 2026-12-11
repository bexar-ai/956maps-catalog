# Starbase & Energy

**[Open in data browser](https://956maps.com/#/starbase-and-energy/catalog.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS rules and DuckDB access patterns.

Starbase / Boca Chica launch complex corridors, FAA airspace and temporary flight restriction zones, Port of Brownsville LNG and energy terminals, wind farms, pipelines, and industrial energy facilities.

## Collections

| Collection | ID | Format | Rows | Documentation |
| --- | --- | --- | ---: | --- |
| [Port of Brownsville LNG Export Terminals (FERC / EIA)](https://956maps.com/#/starbase-and-energy/brownsville-lng-terminals/collection.json) | `brownsville-lng-terminals` | GeoParquet + PMTiles | 3 | [README](brownsville-lng-terminals/README.md) · [AGENTS](brownsville-lng-terminals/AGENTS.md) |
| [FAA / USDOT Commercial Spaceports — SpaceX Boca Chica (Starbase TX)](https://956maps.com/#/starbase-and-energy/bts-ntad-spaceports-starbase/collection.json) | `bts-ntad-spaceports-starbase` | GeoParquet + PMTiles | 1 | [README](bts-ntad-spaceports-starbase/README.md) · [AGENTS](bts-ntad-spaceports-starbase/AGENTS.md) |
| [Cameron County Wind Turbines](https://956maps.com/#/starbase-and-energy/cameron-wind-turbines/collection.json) | `cameron-wind-turbines` | GeoParquet + PMTiles | 260 | [README](cameron-wind-turbines/README.md) · [AGENTS](cameron-wind-turbines/AGENTS.md) |
| [City of Starbase, TX Official Census Boundary (TIGERweb BAS 2026)](https://956maps.com/#/starbase-and-energy/census-starbase-boundary-2026/collection.json) | `census-starbase-boundary-2026` | GeoParquet + PMTiles | 1 | [README](census-starbase-boundary-2026/README.md) · [AGENTS](census-starbase-boundary-2026/AGENTS.md) |
| [EIA Cross-Border Energy Liquids Pipeline Crossing (Cameron County / U.S.–Mexico)](https://956maps.com/#/starbase-and-energy/eia-energy-border-crossings/collection.json) | `eia-energy-border-crossings` | GeoParquet + PMTiles | 1 | [README](eia-energy-border-crossings/README.md) · [AGENTS](eia-energy-border-crossings/AGENTS.md) |
| [EIA Interstate & Intrastate Natural Gas and Petroleum Pipelines (Cameron County)](https://956maps.com/#/starbase-and-energy/eia-energy-pipelines/collection.json) | `eia-energy-pipelines` | GeoParquet + PMTiles | 72 | [README](eia-energy-pipelines/README.md) · [AGENTS](eia-energy-pipelines/AGENTS.md) |
| [EIA Utility-Scale Power Plants — Wind, Solar, Gas & Battery Storage (Cameron County)](https://956maps.com/#/starbase-and-energy/eia-power-plants/collection.json) | `eia-power-plants` | GeoParquet + PMTiles | 21 | [README](eia-power-plants/README.md) · [AGENTS](eia-power-plants/AGENTS.md) |
| [EPA FRS NPDES Wastewater Permits & Outfalls — Starbase, SpaceX, LNG & Port of Brownsville](https://956maps.com/#/starbase-and-energy/epa-npdes-permits/collection.json) | `epa-npdes-permits` | GeoParquet + PMTiles | 938 | [README](epa-npdes-permits/README.md) · [AGENTS](epa-npdes-permits/AGENTS.md) |
| [FAA Class Airspace Boundaries (Cameron County — BRO & HRL Controlled Airspace)](https://956maps.com/#/starbase-and-energy/faa-class-airspace/collection.json) | `faa-class-airspace` | GeoParquet + PMTiles | 17 | [README](faa-class-airspace/README.md) · [AGENTS](faa-class-airspace/AGENTS.md) |
| [FAA Digital Obstacle File (DOF) — Starbase Launch Towers, Megabays & Wind Turbines](https://956maps.com/#/starbase-and-energy/faa-digital-obstacles/collection.json) | `faa-digital-obstacles` | GeoParquet + PMTiles | 773 | [README](faa-digital-obstacles/README.md) · [AGENTS](faa-digital-obstacles/AGENTS.md) |
| [FAA Air Navigation Aids (NAVAIDs — Cameron County)](https://956maps.com/#/starbase-and-energy/faa-navaids/collection.json) | `faa-navaids` | GeoParquet + PMTiles | 3 | [README](faa-navaids/README.md) · [AGENTS](faa-navaids/AGENTS.md) |
| [FAA UAS (Drone) Facility Map LAANC Altitude Ceiling Grid (Cameron County)](https://956maps.com/#/starbase-and-energy/faa-uas-facility-maps/collection.json) | `faa-uas-facility-maps` | GeoParquet + PMTiles | 642 | [README](faa-uas-facility-maps/README.md) · [AGENTS](faa-uas-facility-maps/AGENTS.md) |
| [HIFLD Electric Power Substations (Cameron County ERCOT Grid Nodes)](https://956maps.com/#/starbase-and-energy/hifld-substations/collection.json) | `hifld-substations` | GeoParquet + PMTiles | 58 | [README](hifld-substations/README.md) · [AGENTS](hifld-substations/AGENTS.md) |
| [HIFLD / ORNL Electric Power Transmission Lines (ERCOT Grid — Cameron County)](https://956maps.com/#/starbase-and-energy/hifld-transmission-lines/collection.json) | `hifld-transmission-lines` | GeoParquet + PMTiles | 81 | [README](hifld-transmission-lines/README.md) · [AGENTS](hifld-transmission-lines/AGENTS.md) |
| [Texas RRC Horizontal & Directional Oil/Gas Well Paths (Cameron County)](https://956maps.com/#/starbase-and-energy/rrc-horizontal-well-paths/collection.json) | `rrc-horizontal-well-paths` | GeoParquet + PMTiles | 102 | [README](rrc-horizontal-well-paths/README.md) · [AGENTS](rrc-horizontal-well-paths/AGENTS.md) |
| [Texas RRC LP-Gas (Propane / Liquefied Petroleum Gas) Installations (Cameron County)](https://956maps.com/#/starbase-and-energy/rrc-lpgas-sites/collection.json) | `rrc-lpgas-sites` | GeoParquet + PMTiles | 1,178 | [README](rrc-lpgas-sites/README.md) · [AGENTS](rrc-lpgas-sites/AGENTS.md) |
| [Texas RRC Operator Cleanup Program (OCP) Remediation Sites (Cameron County)](https://956maps.com/#/starbase-and-energy/rrc-ocp-cleanup-sites/collection.json) | `rrc-ocp-cleanup-sites` | GeoParquet + PMTiles | 3 | [README](rrc-ocp-cleanup-sites/README.md) · [AGENTS](rrc-ocp-cleanup-sites/AGENTS.md) |
| [Texas RRC Oil & Gas Wells (Cameron County — with Orphan & Injection Flags)](https://956maps.com/#/starbase-and-energy/rrc-oil-gas-wells/collection.json) | `rrc-oil-gas-wells` | GeoParquet + PMTiles | 460 | [README](rrc-oil-gas-wells/README.md) · [AGENTS](rrc-oil-gas-wells/AGENTS.md) |
| [Texas RRC Regulated Oil & Gas Pipelines (Cameron County — Valley Crossing & Whistler)](https://956maps.com/#/starbase-and-energy/rrc-regulated-pipelines/collection.json) | `rrc-regulated-pipelines` | GeoParquet + PMTiles | 176 | [README](rrc-regulated-pipelines/README.md) · [AGENTS](rrc-regulated-pipelines/AGENTS.md) |
| [City of Starbase, TX Municipal Boundary (Incorporated May 2025)](https://956maps.com/#/starbase-and-energy/starbase-city-limits/collection.json) | `starbase-city-limits` | GeoParquet + PMTiles | 1 | [README](starbase-city-limits/README.md) · [AGENTS](starbase-city-limits/AGENTS.md) |
| [TCEQ Industrial & Municipal Wastewater Permits (SpaceX Starbase, Rio Grande LNG & WWTPs)](https://956maps.com/#/starbase-and-energy/tceq-wastewater-permits/collection.json) | `tceq-wastewater-permits` | GeoParquet + PMTiles | 192 | [README](tceq-wastewater-permits/README.md) · [AGENTS](tceq-wastewater-permits/AGENTS.md) |
| [USGS U.S. Wind Turbine Database (USWTDB) — Cameron County & Border Wind Corridor](https://956maps.com/#/starbase-and-energy/uswtdb-wind-turbines/collection.json) | `uswtdb-wind-turbines` | GeoParquet + PMTiles | 795 | [README](uswtdb-wind-turbines/README.md) · [AGENTS](uswtdb-wind-turbines/AGENTS.md) |

## License & Provenance

Mirrored from public Cameron County, municipal, Texas state, and federal open data portals. See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.
