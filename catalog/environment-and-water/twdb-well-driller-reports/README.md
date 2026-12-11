# TWDB / TDLR Submitted Water Well Driller Reports (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/twdb-well-driller-reports/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Department of Licensing & Regulation (TDLR) Submitted Driller's Reports (SDRDB) archived by TWDB for Cameron County water wells, including proposed use, borehole depth, completion date, and casing details (owner and driller personal PII stripped).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/twdb-well-driller-reports/twdb-well-driller-reports.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ObjectId` | `BIGINT` | 0.0% | Source attribute `ObjectId` (BIGINT; publisher has not released a separate field definition). |
| `WellReportTrackingNumber` | `VARCHAR` | 0.0% | Source attribute `WellReportTrackingNumber` (VARCHAR; publisher has not released a separate field definition). |
| `WellType` | `VARCHAR` | 0.0% | Source attribute `WellType` (VARCHAR; publisher has not released a separate field definition). |
| `ProposedUse` | `VARCHAR` | 0.0% | Source attribute `ProposedUse` (VARCHAR; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `WellStreet` | `VARCHAR` | 0.25% | Source attribute `WellStreet` (VARCHAR; publisher has not released a separate field definition). |
| `WellCity` | `VARCHAR` | 0.76% | Source attribute `WellCity` (VARCHAR; publisher has not released a separate field definition). |
| `WellZipCode` | `VARCHAR` | 18.16% | Source attribute `WellZipCode` (VARCHAR; publisher has not released a separate field definition). |
| `LatitudeDD` | `DOUBLE` | 0.0% | Source attribute `LatitudeDD` (DOUBLE; publisher has not released a separate field definition). |
| `LongitudeDD` | `DOUBLE` | 0.0% | Source attribute `LongitudeDD` (DOUBLE; publisher has not released a separate field definition). |
| `DateOfWellCompletion` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `DateOfWellCompletion` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `BoreholeDepthFt` | `DOUBLE` | 0.04% | Source attribute `BoreholeDepthFt` (DOUBLE; publisher has not released a separate field definition). |
| `InjuriousWaterQuality` | `VARCHAR` | 16.57% | Source attribute `InjuriousWaterQuality` (VARCHAR; publisher has not released a separate field definition). |
| `PluggingReportTrackingNumber` | `VARCHAR` | 73.05% | Source attribute `PluggingReportTrackingNumber` (VARCHAR; publisher has not released a separate field definition). |
| `LocationError` | `BIGINT` | 0.0% | Source attribute `LocationError` (BIGINT; publisher has not released a separate field definition). |
| `WellInfoId` | `BIGINT` | 0.0% | Source attribute `WellInfoId` (BIGINT; publisher has not released a separate field definition). |
| `PlugWellInfoId` | `DOUBLE` | 73.05% | Source attribute `PlugWellInfoId` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Water Development Board (TWDB) / TDLR
- **Upstream source:** [https://www.twdb.texas.gov/groundwater/data/drillersdb.asp](https://www.twdb.texas.gov/groundwater/data/drillersdb.asp)
- **License:** `other` ([Terms of Use](https://www.twdb.texas.gov/groundwater/data/drillersdb.asp))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 2,776
- **PMTiles zoom range:** z8–z10
- **Privacy redactions:** Stripped upstream PII fields: `WellOwner`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
