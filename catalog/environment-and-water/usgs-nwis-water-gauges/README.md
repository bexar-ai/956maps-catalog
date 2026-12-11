# USGS NWIS Stream, Resaca & Groundwater Monitoring Stations (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/usgs-nwis-water-gauges/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS National Water Information System (NWIS) surface-water, coastal, and groundwater monitoring stations in Cameron County (FIPS 48061), flagged with active real-time telemetry status and measured parameters.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-nwis-water-gauges/usgs-nwis-water-gauges.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `agency_cd` | `VARCHAR` | 0.0% | Source attribute `agency_cd` (VARCHAR; publisher has not released a separate field definition). |
| `site_no` | `VARCHAR` | 0.0% | Source attribute `site_no` (VARCHAR; publisher has not released a separate field definition). |
| `station_nm` | `VARCHAR` | 0.0% | Source attribute `station_nm` (VARCHAR; publisher has not released a separate field definition). |
| `site_tp_cd` | `VARCHAR` | 0.0% | Source attribute `site_tp_cd` (VARCHAR; publisher has not released a separate field definition). |
| `dec_lat_va` | `VARCHAR` | 0.0% | Source attribute `dec_lat_va` (VARCHAR; publisher has not released a separate field definition). |
| `dec_long_va` | `VARCHAR` | 0.0% | Source attribute `dec_long_va` (VARCHAR; publisher has not released a separate field definition). |
| `coord_acy_cd` | `VARCHAR` | 0.0% | Source attribute `coord_acy_cd` (VARCHAR; publisher has not released a separate field definition). |
| `dec_coord_datum_cd` | `VARCHAR` | 0.0% | Source attribute `dec_coord_datum_cd` (VARCHAR; publisher has not released a separate field definition). |
| `alt_va` | `DOUBLE` | 41.48% | Source attribute `alt_va` (DOUBLE; publisher has not released a separate field definition). |
| `alt_acy_va` | `VARCHAR` | 41.48% | Source attribute `alt_acy_va` (VARCHAR; publisher has not released a separate field definition). |
| `alt_datum_cd` | `VARCHAR` | 41.48% | Source attribute `alt_datum_cd` (VARCHAR; publisher has not released a separate field definition). |
| `huc_cd` | `VARCHAR` | 11.11% | Source attribute `huc_cd` (VARCHAR; publisher has not released a separate field definition). |
| `is_active_realtime` | `BOOLEAN` | 0.0% | Source attribute `is_active_realtime` (BOOLEAN; publisher has not released a separate field definition). |
| `active_parameters` | `VARCHAR` | 92.59% | Source attribute `active_parameters` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS)
- **Upstream source:** [https://waterdata.usgs.gov/tx/nwis/rt](https://waterdata.usgs.gov/tx/nwis/rt)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 135
- **PMTiles zoom range:** z8–z8
- **Mirror sync timestamp:** See `updated` in `collection.json`.
