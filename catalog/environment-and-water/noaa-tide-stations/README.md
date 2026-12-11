# NOAA CO-OPS Coastal Tide & Storm Surge Telemetry Stations (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/noaa-tide-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active NOAA CO-OPS coastal tide, storm surge, and water-level telemetry stations in Cameron County: Port Isabel (8779770), South Padre Island Brazos Santiago (8779749, across the pass from Starbase), South Padre Island Coast Guard Station (8779748), and Realitos Peninsula / Laguna Madre (8779280).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-tide-stations/noaa-tide-stations.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `station_id` | `VARCHAR` | 0.0% | 7-digit NOAA CO-OPS station identifier. |
| `station_name` | `VARCHAR` | 0.0% | Source attribute `station_name` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `latitude` | `DOUBLE` | 0.0% | Source attribute `latitude` (DOUBLE; publisher has not released a separate field definition). |
| `longitude` | `DOUBLE` | 0.0% | Source attribute `longitude` (DOUBLE; publisher has not released a separate field definition). |
| `tidal` | `BOOLEAN` | 0.0% | Source attribute `tidal` (BOOLEAN; publisher has not released a separate field definition). |
| `shefcode` | `VARCHAR` | 0.0% | Source attribute `shefcode` (VARCHAR; publisher has not released a separate field definition). |
| `timezone_corr` | `BIGINT` | 0.0% | Source attribute `timezone_corr` (BIGINT; publisher has not released a separate field definition). |
| `observed_at_gmt` | `VARCHAR` | 0.0% | UTC/GMT timestamp of the snapshot water level reading. |
| `latest_water_level_ft_mllw` | `DOUBLE` | 0.0% | Observed water level in feet relative to Mean Lower Low Water (MLLW) at catalog snapshot time. |
| `quality_flag` | `VARCHAR` | 0.0% | Source attribute `quality_flag` (VARCHAR; publisher has not released a separate field definition). |
| `station_page_url` | `VARCHAR` | 0.0% | Source attribute `station_page_url` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** NOAA Center for Operational Oceanographic Products and Services (CO-OPS)
- **Upstream source:** [https://tidesandcurrents.noaa.gov/](https://tidesandcurrents.noaa.gov/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 4
- **PMTiles zoom range:** z8–z8
- **Mirror sync timestamp:** See `updated` in `collection.json`.
