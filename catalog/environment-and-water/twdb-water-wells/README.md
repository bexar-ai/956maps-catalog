# TWDB Groundwater Database (GWDB) Water Wells (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/twdb-water-wells/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Water Development Board (TWDB) Groundwater Database (GWDB) monitored water wells in Cameron County, with state well number, aquifer, well depth, water use, and surface elevation (personal owner PII stripped).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/twdb-water-wells/twdb-water-wells.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `ObjectId` | `BIGINT` | 0.0% | Source attribute `ObjectId` (BIGINT; publisher has not released a separate field definition). |
| `StateWellNumber` | `VARCHAR` | 0.0% | Source attribute `StateWellNumber` (VARCHAR; publisher has not released a separate field definition). |
| `PrimaryWaterUse` | `VARCHAR` | 0.9% | Source attribute `PrimaryWaterUse` (VARCHAR; publisher has not released a separate field definition). |
| `Elevation` | `BIGINT` | 0.0% | Source attribute `Elevation` (BIGINT; publisher has not released a separate field definition). |
| `WaterLevelObservationType` | `VARCHAR` | 0.18% | Source attribute `WaterLevelObservationType` (VARCHAR; publisher has not released a separate field definition). |
| `WaterQualityAvailable` | `VARCHAR` | 0.0% | Source attribute `WaterQualityAvailable` (VARCHAR; publisher has not released a separate field definition). |
| `AquiferCodeName` | `VARCHAR` | 0.0% | Source attribute `AquiferCodeName` (VARCHAR; publisher has not released a separate field definition). |
| `CoordDDLat` | `DOUBLE` | 0.0% | Source attribute `CoordDDLat` (DOUBLE; publisher has not released a separate field definition). |
| `CoordDDLong` | `DOUBLE` | 0.0% | Source attribute `CoordDDLong` (DOUBLE; publisher has not released a separate field definition). |
| `CountyName` | `VARCHAR` | 0.0% | Source attribute `CountyName` (VARCHAR; publisher has not released a separate field definition). |
| `WellType` | `VARCHAR` | 0.0% | Source attribute `WellType` (VARCHAR; publisher has not released a separate field definition). |
| `WellDepth` | `DOUBLE` | 2.53% | Source attribute `WellDepth` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Water Development Board (TWDB)
- **Upstream source:** [https://www.twdb.texas.gov/groundwater/data/gwdbrpt.asp](https://www.twdb.texas.gov/groundwater/data/gwdbrpt.asp)
- **License:** `other` ([Terms of Use](https://www.twdb.texas.gov/groundwater/data/gwdbrpt.asp))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 554
- **PMTiles zoom range:** z8–z8
- **Privacy redactions:** Stripped upstream PII fields: `OwnerName`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
