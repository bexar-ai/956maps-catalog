# Cameron County Police Stations, Law Enforcement Agencies & Courthouses

**[Open in data browser](https://956maps.com/#/safety-and-emergency/cameron-police-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

## Overview

Harmonized countywide point inventory (35 facilities) of municipal police departments, Cameron County Sheriff's Office, constable precincts, school district and port police, and county courthouses in Cameron County. Combines FEMA RAPT / HIFLD Local Law Enforcement Locations, USGS National Map Structures Police Stations (L18) and Courthouses (L5), and Harlingen Police Department HQ, deduplicated within 150 meters with `ori` cross-walked where applicable and all `TELEPHONE`/`Number` columns removed.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT city, facility_type, count(*) AS facilities
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-police-stations/cameron-police-stations.parquet')
GROUP BY 1, 2
ORDER BY facilities DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `name` | `VARCHAR` | 0.0% | Law enforcement facility or courthouse name. |
| `facility_type` | `VARCHAR` | 0.0% | Facility classification (e.g., `LOCAL`, `COUNTY`, `Police Station`, `Courthouse`). |
| `ori` | `VARCHAR` | 22.86% | Mapped 9-character FBI ORI where matched to a Cameron County agency. |
| `address` | `VARCHAR` | 0.0% | Facility street address. |
| `city` | `VARCHAR` | 0.0% | Municipality or community. |
| `state` | `VARCHAR` | 0.0% | Two-letter state code (`TX`). |
| `zip_code` | `VARCHAR` | 0.0% | 5-digit ZIP code. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `status` | `VARCHAR` | 17.14% | Operational status from FEMA RAPT/HIFLD where available. |
| `naics_desc` | `VARCHAR` | 0.0% | NAICS industry classification. |
| `ft_sworn` | `DOUBLE` | 25.71% | Full-time sworn officer headcount from legacy HIFLD/CSLLEA where available (use `fbi-cameron-police-staffing` for current 2025 counts). |
| `ft_civilian` | `DOUBLE` | 25.71% | Full-time civilian headcount from legacy HIFLD/CSLLEA where available. |
| `source_dataset` | `VARCHAR` | 0.0% | Upstream federal or municipal source layer. |
| `latitude` | `DOUBLE` | 0.0% | WGS84 latitude (decimal degrees). |
| `longitude` | `DOUBLE` | 0.0% | WGS84 longitude (decimal degrees). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |
## Known Biases, Caveats & Data Preparation

- Deduplicated within 150 meters preferring FEMA RAPT/HIFLD attributes over USGS Structures pins.
- All `TELEPHONE` and `Number` columns have been stripped.
- Legacy `ft_sworn` / `ft_civilian` attributes from HIFLD/CSLLEA are historical reference fields; use `fbi-cameron-police-staffing` for authoritative 1960–2025 annual staffing counts.

## Official References & Provenance

- **Producer:** [FEMA RAPT / HIFLD, USGS National Map Structures & City of Harlingen GIS](https://www.fema.gov/emergency-managers/practitioners/resilience-analysis-and-planning-tool)
- **Authoritative source page:** [https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Local_Law_Enforcement_Locations_RAPT/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Local_Law_Enforcement_Locations_RAPT/FeatureServer/0)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (FEMA/USGS) & Municipal Public GIS](https://www.usa.gov/government-copyright))
- **Native CRS:** `EPSG:4326` (WGS84)

## Known Upstream Notes

- Backfilled canonical FBI/TX DPS ORI identifiers for 9 police facilities (NULL ORIs reduced from 17 to 8; remaining NULL rows are facilities/sub-departments without a distinct FBI ORI such as the Cameron County Courthouse or small ISD/airport units).
