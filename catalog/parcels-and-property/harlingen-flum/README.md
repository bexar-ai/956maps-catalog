# City of Harlingen Future Land Use Map (FLUM)

**[Open in data browser](https://956maps.com/#/parcels-and-property/harlingen-flum/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

41,334 parcel-level Existing Land Use (EXLU) and Future Land Use (FLU) polygons.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/harlingen-flum/harlingen-flum.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | OBJECTID_12 (source field `OBJECTID`). |
| `GEO_ID` | `VARCHAR` | 0.41% | Source attribute `GEO_ID` (VARCHAR; publisher has not released a separate field definition). |
| `situsDispl` | `VARCHAR` | 1.22% | Source attribute `situsDispl` (VARCHAR; publisher has not released a separate field definition). |
| `yrBuilt` | `BIGINT` | 30.85% | Source attribute `yrBuilt` (DOUBLE; publisher has not released a separate field definition). |
| `EXLU` | `VARCHAR` | 0.0% | EXLU Abbrv (source field `EXLU`). |
| `EXLU_Desc` | `VARCHAR` | 0.0% | EXLU Label (source field `EXLU_Desc`). |
| `calcAcres` | `DOUBLE` | 0.0% | Source attribute `calcAcres` (DOUBLE; publisher has not released a separate field definition). |
| `FLU` | `VARCHAR` | 96.48% | FLU Abbrv (source field `FLU`). |
| `FLU_Desc` | `VARCHAR` | 0.0% | FLU Label (source field `FLU_Desc`). |
| `Jurisdiction` | `VARCHAR` | 0.0% | City or ETJ? (source field `Jurisdiction`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream `FLU` code is `NULL` on 39,881 of 41,334 rows (96.5%) while `FLU_Desc` is 100% populated; use `FLU_Desc` for complete land-use classification.
- `yrBuilt` was cast from `DOUBLE` to integer with `0` placeholders (12,747 rows) mapped to `NULL`.

## License & Provenance

- **Producer:** City of Harlingen Planning & Development / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HarlingenFLUM/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HarlingenFLUM/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 41,334
- **PMTiles zoom range:** z8–z13

- **Privacy redactions:** Stripped upstream PII/account fields: `addr1`, `owner`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
