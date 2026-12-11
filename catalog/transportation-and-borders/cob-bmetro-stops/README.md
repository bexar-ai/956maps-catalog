# Brownsville Metro (BMetro) Bus Stops

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-bmetro-stops/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

576 active BMetro bus stop locations (updated Oct 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bmetro-stops/cob-bmetro-stops.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `stop_id` | `VARCHAR` | 8.51% | Source attribute `stop_id` (VARCHAR; publisher has not released a separate field definition). |
| `stop_code` | `VARCHAR` | 0.0% | Source attribute `stop_code` (VARCHAR; publisher has not released a separate field definition). |
| `stop_name` | `VARCHAR` | 0.0% | Source attribute `stop_name` (VARCHAR; publisher has not released a separate field definition). |
| `stop_desc` | `INTEGER` | 100.0% | Source attribute `stop_desc` (VARCHAR; publisher has not released a separate field definition). |
| `stop_lat` | `VARCHAR` | 0.35% | Source attribute `stop_lat` (VARCHAR; publisher has not released a separate field definition). |
| `stop_lon` | `VARCHAR` | 0.35% | Source attribute `stop_lon` (VARCHAR; publisher has not released a separate field definition). |
| `stop_url` | `INTEGER` | 100.0% | Source attribute `stop_url` (VARCHAR; publisher has not released a separate field definition). |
| `location_t` | `VARCHAR` | 8.51% | Source attribute `location_t` (VARCHAR; publisher has not released a separate field definition). |
| `parent_sta` | `INTEGER` | 100.0% | Source attribute `parent_sta` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream `stop_lat`/`stop_lon` text columns disagree with the authoritative point `geometry` by `> 0.0001°` on 10 stops (e.g., stop `420`); use `geometry` for spatial joins.

## License & Provenance

- **Producer:** City of Brownsville / BMetro
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BMetro_Bus_Stops_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BMetro_Bus_Stops_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 576
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
