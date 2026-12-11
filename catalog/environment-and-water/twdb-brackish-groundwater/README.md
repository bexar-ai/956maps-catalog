# TWDB Brackish Groundwater (BRACS) Wells (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/twdb-brackish-groundwater/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TWDB Brackish Resources Aquifer Characterization System (BRACS) well records in Cameron County — a foundational dataset for Rio Grande Valley brackish desalination supply planning (e.g., Southmost Regional Water Authority).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/twdb-brackish-groundwater/twdb-brackish-groundwater.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `ObjectId` | `BIGINT` | 0.0% | Source attribute `ObjectId` (BIGINT; publisher has not released a separate field definition). |
| `WellId` | `VARCHAR` | 0.0% | Source attribute `WellId` (VARCHAR; publisher has not released a separate field definition). |
| `SourceWellData` | `VARCHAR` | 0.0% | Source attribute `SourceWellData` (VARCHAR; publisher has not released a separate field definition). |
| `ApiNumber` | `DOUBLE` | 79.41% | Source attribute `ApiNumber` (DOUBLE; publisher has not released a separate field definition). |
| `CountyName` | `VARCHAR` | 0.0% | Source attribute `CountyName` (VARCHAR; publisher has not released a separate field definition). |
| `DepthWell` | `DOUBLE` | 9.34% | Source attribute `DepthWell` (DOUBLE; publisher has not released a separate field definition). |
| `DepthTotal` | `DOUBLE` | 0.21% | Source attribute `DepthTotal` (DOUBLE; publisher has not released a separate field definition). |
| `DrillDate` | `VARCHAR` | 0.0% | Source attribute `DrillDate` (VARCHAR; publisher has not released a separate field definition). |
| `KellyBushingHeight` | `BIGINT` | 0.0% | Source attribute `KellyBushingHeight` (BIGINT; publisher has not released a separate field definition). |
| `WellType` | `VARCHAR` | 0.0% | Source attribute `WellType` (VARCHAR; publisher has not released a separate field definition). |
| `LatitudeDD` | `DOUBLE` | 0.0% | Source attribute `LatitudeDD` (DOUBLE; publisher has not released a separate field definition). |
| `LongitudeDD` | `DOUBLE` | 0.0% | Source attribute `LongitudeDD` (DOUBLE; publisher has not released a separate field definition). |
| `WellNumber` | `VARCHAR` | 18.68% | Source attribute `WellNumber` (VARCHAR; publisher has not released a separate field definition). |
| `TrackNumber` | `DOUBLE` | 88.11% | Source attribute `TrackNumber` (DOUBLE; publisher has not released a separate field definition). |
| `StateWellNumber` | `DOUBLE` | 36.73% | Source attribute `StateWellNumber` (DOUBLE; publisher has not released a separate field definition). |
| `WaterSourceCode` | `VARCHAR` | 91.08% | Source attribute `WaterSourceCode` (VARCHAR; publisher has not released a separate field definition). |
| `QNumber` | `VARCHAR` | 71.13% | Source attribute `QNumber` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Water Development Board (TWDB)
- **Upstream source:** [https://www.twdb.texas.gov/innovativewater/bracs/](https://www.twdb.texas.gov/innovativewater/bracs/)
- **License:** `other` ([Terms of Use](https://www.twdb.texas.gov/innovativewater/bracs/))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 471
- **PMTiles zoom range:** z8–z8
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Privacy & Data Quality Notes

- **PII removal:** Removed the upstream `OWNER` column from both GeoParquet and PMTiles because it contained individual private landowner names tied to well coordinates.
- **Date normalization:** Converted 110 malformed TWDB placeholder `DrillDate` strings (e.g., `00/00/0000`, `00/00/1952`) to `NULL`.

