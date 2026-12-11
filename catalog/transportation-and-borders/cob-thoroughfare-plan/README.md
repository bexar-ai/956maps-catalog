# City of Brownsville Thoroughfare Plan (2026)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-thoroughfare-plan/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

595 planned and existing thoroughfare segments per Resolution 2023-115 / 2026 update.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-thoroughfare-plan/cob-thoroughfare-plan.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 8.24% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `StudyArea` | `BIGINT` | 0.0% | Source attribute `StudyArea` (BIGINT; publisher has not released a separate field definition). |
| `ATG_PPug` | `BIGINT` | 0.0% | Source attribute `ATG_PPug` (BIGINT; publisher has not released a separate field definition). |
| `Class` | `VARCHAR` | 0.0% | Source attribute `Class` (VARCHAR; publisher has not released a separate field definition). |
| `PropROW` | `VARCHAR` | 4.37% | Source attribute `PropROW` (VARCHAR; publisher has not released a separate field definition). |
| `PropLanes` | `VARCHAR` | 4.37% | Source attribute `PropLanes` (VARCHAR; publisher has not released a separate field definition). |
| `Context` | `VARCHAR` | 0.0% | Source attribute `Context` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BTX_Thoroughfare_Plan_2026___3October2023__Res2023_115_WFL1/FeatureServer/2](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/BTX_Thoroughfare_Plan_2026___3October2023__Res2023_115_WFL1/FeatureServer/2)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 595
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
