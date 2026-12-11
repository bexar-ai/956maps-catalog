# FAA Air Navigation Aids (NAVAIDs — Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/faa-navaids/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FAA ground-based radio air navigation aids (VOR/VORTAC/NDB/DME stations) serving Cameron County aviation corridors around Brownsville and Harlingen.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-navaids/faa-navaids.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `GLOBAL_ID` | `VARCHAR` | 0.0% | Source attribute `GLOBAL_ID` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE_CODE` | `BIGINT` | 0.0% | Source attribute `TYPE_CODE` (BIGINT; publisher has not released a separate field definition). |
| `IDENT` | `VARCHAR` | 0.0% | Source attribute `IDENT` (VARCHAR; publisher has not released a separate field definition). |
| `CHANNEL` | `DOUBLE` | 100.0% | Source attribute `CHANNEL` (INTEGER; publisher has not released a separate field definition). |
| `NAS_USE` | `BIGINT` | 0.0% | Source attribute `NAS_USE` (BIGINT; publisher has not released a separate field definition). |
| `CLASS_TXT` | `VARCHAR` | 0.0% | Source attribute `CLASS_TXT` (VARCHAR; publisher has not released a separate field definition). |
| `NAME_TXT` | `VARCHAR` | 0.0% | Source attribute `NAME_TXT` (VARCHAR; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTRY` | `VARCHAR` | 0.0% | Source attribute `COUNTRY` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 0.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `REMARKS` | `VARCHAR` | 33.33% | Source attribute `REMARKS` (VARCHAR; publisher has not released a separate field definition). |
| `AK_LOW` | `BIGINT` | 0.0% | Source attribute `AK_LOW` (BIGINT; publisher has not released a separate field definition). |
| `AK_HIGH` | `BIGINT` | 0.0% | Source attribute `AK_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `US_LOW` | `BIGINT` | 0.0% | Source attribute `US_LOW` (BIGINT; publisher has not released a separate field definition). |
| `US_HIGH` | `BIGINT` | 0.0% | Source attribute `US_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `US_AREA` | `BIGINT` | 0.0% | Source attribute `US_AREA` (BIGINT; publisher has not released a separate field definition). |
| `PACIFIC` | `BIGINT` | 0.0% | Source attribute `PACIFIC` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Aviation Administration (FAA ADDS)
- **Upstream source:** [https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/NAVAIDSystem/FeatureServer/0](https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/NAVAIDSystem/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `3`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
