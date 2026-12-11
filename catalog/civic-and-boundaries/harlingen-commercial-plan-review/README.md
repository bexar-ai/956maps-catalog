# City of Harlingen Commercial Plan Review & Permits Tracker

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/harlingen-commercial-plan-review/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

145 active commercial development plan review points with permit number, project name, address, type, and review status.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-commercial-plan-review/harlingen-commercial-plan-review.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PermitNumber` | `VARCHAR` | 0.0% | Permit Number (source field `PermitNumber`). |
| `ProjectName` | `VARCHAR` | 0.0% | Project Name (source field `ProjectName`). |
| `ProjectAddress` | `VARCHAR` | 0.69% | Project Address (source field `ProjectAddress`). |
| `PropertyID` | `VARCHAR` | 0.69% | Property ID (source field `PropertyID`). |
| `PermitType` | `VARCHAR` | 0.69% | Permit Type (source field `PermitType`). |
| `CurrentStatus` | `VARCHAR` | 11.72% | Current Status (source field `CurrentStatus`). |
| `StatusDate` | `VARCHAR` | 15.17% | Status Date (source field `StatusDate`). |
| `Field` | `INTEGER` | 100.0% | Source attribute `Field` (INTEGER; publisher has not released a separate field definition). |
| `Apartment` | `VARCHAR` | 92.41% | Source attribute `Apartment` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen Planning & Development / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/CommercialPlanReviewTracking/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/CommercialPlanReviewTracking/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 145
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
