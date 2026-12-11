# Cameron County Fire Stations & EMS / Ambulance Facilities

**[Open in data browser](https://956maps.com/#/safety-and-emergency/cameron-fire-ems-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

## Overview

Countywide fire protection and emergency medical services (EMS) facility locations (29 points) compiled from the USGS National Map Structures Fire Stations/EMS (Layer 16) and Ambulance Services (Layer 15) services and clipped to Cameron County. Note: Cameron County does not publish a public Emergency Services District (ESD) boundary polygon layer on its ArcGIS Online portal; Cameron County ESD #1 contracts rural fire/EMS protection across unincorporated county territory anchored by these volunteer and municipal stations (see also municipal `harlingen-fire-stations` for Harlingen's local layer).

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT city, facility_type, count(*) AS stations
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-fire-ems-stations/cameron-fire-ems-stations.parquet')
GROUP BY 1, 2
ORDER BY stations DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `permanent_id` | `VARCHAR` | 0.0% | USGS National Structures Dataset permanent identifier. |
| `name` | `VARCHAR` | 0.0% | Fire station or EMS facility name. |
| `facility_type` | `VARCHAR` | 0.0% | Facility category (`Fire Station / EMS` or `Ambulance / EMS Service`). |
| `address` | `VARCHAR` | 0.0% | Street address of the facility. |
| `city` | `VARCHAR` | 0.0% | Municipality or community. |
| `state` | `VARCHAR` | 0.0% | Two-letter state abbreviation (`TX`). |
| `zip_code` | `VARCHAR` | 0.0% | 5-digit ZIP code. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `fcode` | `BIGINT` | 0.0% | USGS National Structures Dataset feature code. |
| `source_dataset` | `VARCHAR` | 0.0% | Upstream USGS National Map layer provenance. |
| `latitude` | `DOUBLE` | 0.0% | WGS84 latitude (decimal degrees). |
| `longitude` | `DOUBLE` | 0.0% | WGS84 longitude (decimal degrees). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Known Biases, Caveats & Data Preparation

- **Upstream ESD boundary gap:** Neither Cameron County GIS nor Texas state portals publish a public polygon layer for Cameron County Emergency Services District No. 1 (ESD #1); countywide fire/EMS response coverage is anchored by these station locations.
- Deduplicated within 100 m across USGS Layer 16 and Layer 15 to avoid overlapping dual fire/EMS station pins.
- Contains zero personal PII.

## Official References & Provenance

- **Producer:** [U.S. Geological Survey (USGS National Map Structures)](https://www.usgs.gov/core-science-systems/ngp/tnm-delivery)
- **Authoritative source page:** [https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer/16](https://carto.nationalmap.gov/arcgis/rest/services/structures/MapServer/16)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** `EPSG:4326` (WGS84)
