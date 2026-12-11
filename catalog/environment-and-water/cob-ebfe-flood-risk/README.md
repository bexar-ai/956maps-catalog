# Brownsville / Cameron County Estimated Base Flood Elevation (EBFE) Risk

**[Open in data browser](https://956maps.com/#/environment-and-water/cob-ebfe-flood-risk/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

High-resolution Base Level Engineering flood extent/risk polygons hosted on cobgis.brownsvilletx.gov (85.6k total / 47.8k in Cameron bbox).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cob-ebfe-flood-risk/cob-ebfe-flood-risk.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `ar_revert` | `VARCHAR` | 0.0% | AR_REVERT (source field `ar_revert`). |
| `static_bfe` | `BIGINT` | 0.0% | STATIC_BFE (source field `static_bfe`). |
| `ar_subtrv` | `VARCHAR` | 0.0% | AR_SUBTRV (source field `ar_subtrv`). |
| `dep_revert` | `BIGINT` | 0.0% | DEP_REVERT (source field `dep_revert`). |
| `sfha_tf` | `VARCHAR` | 0.0% | SFHA_TF (source field `sfha_tf`). |
| `version_id` | `VARCHAR` | 0.0% | VERSION_ID (source field `version_id`). |
| `velocity` | `BIGINT` | 0.0% | VELOCITY (source field `velocity`). |
| `v_datum` | `VARCHAR` | 0.0% | V_DATUM (source field `v_datum`). |
| `study_typ` | `VARCHAR` | 0.0% | STUDY_TYP (source field `study_typ`). |
| `est_risk` | `VARCHAR` | 0.0% | EST_Risk (source field `est_risk`). |
| `source_cit` | `VARCHAR` | 0.0% | SOURCE_CIT (source field `source_cit`). |
| `dual_zone` | `VARCHAR` | 0.0% | DUAL_ZONE (source field `dual_zone`). |
| `est_id` | `VARCHAR` | 0.0% | EST_ID (source field `est_id`). |
| `est_ar_id` | `VARCHAR` | 0.0% | EST_AR_ID (source field `est_ar_id`). |
| `depth` | `BIGINT` | 0.0% | DEPTH (source field `depth`). |
| `len_unit` | `VARCHAR` | 0.0% | LEN_UNIT (source field `len_unit`). |
| `bfe_revert` | `BIGINT` | 0.0% | BFE_REVERT (source field `bfe_revert`). |
| `zone_subty` | `VARCHAR` | 0.0% | ZONE_SUBTY (source field `zone_subty`). |
| `vel_unit` | `VARCHAR` | 0.0% | VEL_UNIT (source field `vel_unit`). |
| `fld_zone` | `VARCHAR` | 0.0% | FLD_ZONE (source field `fld_zone`). |
| `SHAPE__Length` | `DOUBLE` | 0.0% | Source attribute `SHAPE__Length` (DOUBLE; publisher has not released a separate field definition). |
| `objectid` | `BIGINT` | 0.0% | OBJECTID (source field `objectid`). |
| `SHAPE__Area` | `DOUBLE` | 0.0% | Source attribute `SHAPE__Area` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville Enterprise GIS / FEMA BLE
- **Upstream source:** [https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/EBFE_Flood_Extent_Risk/FeatureServer/0](https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/EBFE_Flood_Extent_Risk/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 51,214
- **PMTiles zoom range:** z8–z15
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Data Quality & Optimization Notes

- **Upstream triple-load deduplication:** Removed 6,142 duplicate polygons (3,071 upstream FEMA BLE polygons were triple-loaded with distinct `objectid`/`est_ar_id`).
- **Cameron County clip:** Clipped strictly to the Cameron County boundary (`45,072 -> 35,735` polygons), removing Hidalgo and Willacy County spillover.
- **Sentinels & domain codes:** Replaced FEMA `-9999` sentinels with `NULL` across `static_bfe`, `depth`, `velocity`, `bfe_revert`, and `dep_revert`; decoded `zone_subty = '0500'` to `'0.2 PCT ANNUAL CHANCE FLOOD HAZARD'`.
- **Geometry & storage optimization:** Applied 0.5 m topology-preserving Douglas-Peucker simplification and `1e-6°` (~11 cm) precision snapping (well within ±2–5 m BLE horizontal accuracy), Hilbert ordering, `float32` GeoParquet 1.1 `bbox`, `ROW_GROUP_SIZE=1024`, and ZSTD-15.
