# Cameron County Hospitals & Acute Care Medical Centers

**[Open in data browser](https://956maps.com/#/safety-and-emergency/cameron-hospitals/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

## Overview

Harmonized point inventory of hospitals and medical centers (11 facilities) in Cameron County (including Valley Baptist Medical Center Brownsville & Harlingen, Valley Regional Medical Center, Harlingen Medical Center, Rio Grande State Center, and specialty/rehabilitation facilities). Combines FEMA Region 6 HIFLD Hospitals and USGS National Map Structures Hospitals (Layer 14), deduplicated within 200 meters with `TELEPHONE` fields stripped.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT name, city, facility_type, status, beds, trauma_level, helipad
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-hospitals/cameron-hospitals.parquet')
ORDER BY beds DESC NULLS LAST;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `name` | `VARCHAR` | 0.0% | Hospital or medical center name. |
| `facility_type` | `VARCHAR` | 0.0% | Hospital type (e.g., `GENERAL ACUTE CARE`, `PSYCHIATRIC`, `REHABILITATION`). |
| `status` | `VARCHAR` | 0.0% | Operational status (`OPEN` or `CLOSED` where reported by HIFLD). |
| `owner_type` | `VARCHAR` | 0.0% | Hospital ownership category (`PROPRIETARY`, `NON-PROFIT`, `GOVERNMENT - STATE`, etc.). |
| `beds` | `DOUBLE` | 9.09% | Licensed bed count reported by HIFLD (null where unavailable). |
| `trauma_level` | `VARCHAR` | 63.64% | Designated trauma center level (e.g., `LEVEL II`, `LEVEL III`, `LEVEL IV`, or `NOT AVAILABLE`). |
| `helipad` | `VARCHAR` | 0.0% | Helipad indicator (`Y`/`N`). |
| `address` | `VARCHAR` | 0.0% | Facility street address. |
| `city` | `VARCHAR` | 0.0% | Municipality. |
| `state` | `VARCHAR` | 0.0% | Two-letter state code (`TX`). |
| `zip_code` | `VARCHAR` | 0.0% | 5-digit ZIP code. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `naics_desc` | `VARCHAR` | 0.0% | NAICS healthcare industry description. |
| `source_dataset` | `VARCHAR` | 0.0% | Upstream federal source layer. |
| `latitude` | `DOUBLE` | 0.0% | WGS84 latitude (decimal degrees). |
| `longitude` | `DOUBLE` | 0.0% | WGS84 longitude (decimal degrees). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |

## Known Biases, Caveats & Data Preparation

- Deduplicated within 200 meters preferring FEMA Region 6 HIFLD attributes (beds, trauma level, helipad) over USGS Layer 14 pins.
- Sentinel `-999` values in HIFLD bed counts are normalized to `NULL`, and `TELEPHONE` fields are stripped.
- Check `status` before emergency-capacity analysis, as HIFLD retains historically closed facilities with `status = 'CLOSED'`.

## Official References & Provenance

- **Producer:** [FEMA Region 6 (HIFLD) & U.S. Geological Survey (USGS)](https://www.fema.gov/)
- **Authoritative source page:** [https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Region_6_Hospitals_HIFLD/FeatureServer/0](https://services.arcgis.com/XG15cJAlne2vxtgt/arcgis/rest/services/Region_6_Hospitals_HIFLD/FeatureServer/0)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** `EPSG:4326` (WGS84)
