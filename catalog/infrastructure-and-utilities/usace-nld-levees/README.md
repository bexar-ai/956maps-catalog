# USACE National Levee Database (NLD) — USIBWC Lower Rio Grande Levee Systems

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/usace-nld-levees/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FEMA-accredited USIBWC Lower Rio Grande Flood Control Project levee alignments in Cameron County (Lower Rio Grande Levee System, Left Floodway, and Right Floodway) from the USACE National Levee Database, including system-wide protected population (546,740 people), structures at risk (190,441), and accreditation ratings.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/usace-nld-levees/usace-nld-levees.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `system_id` | `BIGINT` | 0.0% | USACE National Levee Database unique levee system identifier. |
| `system_name` | `VARCHAR` | 0.0% | Source attribute `system_name` (VARCHAR; publisher has not released a separate field definition). |
| `counties` | `VARCHAR` | 0.0% | Source attribute `counties` (VARCHAR; publisher has not released a separate field definition). |
| `states` | `VARCHAR` | 0.0% | Source attribute `states` (VARCHAR; publisher has not released a separate field definition). |
| `people_at_risk` | `BIGINT` | 0.0% | Total population in the leveed area protected by the full regional levee system (across Cameron/Hidalgo/Willacy counties). |
| `structures_at_risk` | `BIGINT` | 0.0% | Total structures in the leveed area protected by the full regional levee system. |
| `property_value_usd` | `INTEGER` | 100.0% | Source attribute `property_value_usd` (INTEGER; publisher has not released a separate field definition). |
| `levee_miles` | `DOUBLE` | 0.0% | Source attribute `levee_miles` (DOUBLE; publisher has not released a separate field definition). |
| `fema_accreditation_rating` | `VARCHAR` | 0.0% | FEMA NFIP levee accreditation status. |
| `levee_safety_action_class` | `INTEGER` | 100.0% | Source attribute `levee_safety_action_class` (INTEGER; publisher has not released a separate field definition). |
| `sponsor_type` | `INTEGER` | 100.0% | Source attribute `sponsor_type` (INTEGER; publisher has not released a separate field definition). |
| `river_basin` | `INTEGER` | 100.0% | Source attribute `river_basin` (INTEGER; publisher has not released a separate field definition). |
| `usace_district` | `INTEGER` | 100.0% | Source attribute `usace_district` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers (USACE NLD) / USIBWC
- **Upstream source:** [https://levees.sec.usace.army.mil/](https://levees.sec.usace.army.mil/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 3
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
