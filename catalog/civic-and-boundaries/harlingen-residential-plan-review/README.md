# City of Harlingen Residential Plan Review & Permits Tracker

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/harlingen-residential-plan-review/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

439 residential development/new single-family dwelling (NSFD) plan review points with permit number and status.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/harlingen-residential-plan-review/harlingen-residential-plan-review.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PermitNumber` | `VARCHAR` | 0.0% | Permit Number (source field `PermitNumber`). |
| `ProjectType` | `VARCHAR` | 0.0% | Project Type (source field `ProjectType`). |
| `ProjectAddress` | `VARCHAR` | 0.0% | Project Address (source field `ProjectAddress`). |
| `PropertyID` | `VARCHAR` | 19.13% | Property ID (source field `PropertyID`). |
| `CurrentStatus` | `VARCHAR` | 21.18% | Current Status (source field `CurrentStatus`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Upstream City of Harlingen GIS geocoding outlier: Permit `26-3377` (`OBJECTID 535`, `1969 DEAN DRIVE`, `PropertyID 111737`) is geocoded to `(-97.1695, 26.1125)` on South Padre Island (~52 km east of Harlingen), extending the layer's eastern bounding box.
- Dropped 100%-null `StatusDate` column.

## License & Provenance

- **Producer:** City of Harlingen Planning & Development / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/ResidentialPlanReviewTrackingCorrect/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/ResidentialPlanReviewTrackingCorrect/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 439
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
