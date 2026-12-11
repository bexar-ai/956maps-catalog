# FEMA National Flood Hazard Layer (NFHL) Flood Zones (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/fema-nfhl-flood-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official FEMA National Flood Hazard Layer (NFHL) flood hazard zone polygons for Cameron County (DFIRM 48061C), including coastal high-velocity wave action Zone VE along South Padre Island, Port Isabel, and Boca Chica / Starbase, 100-year Special Flood Hazard Areas (Zones A, AE, AH, AO), regulatory floodways, and Zone X sub-types.

## Data Notes

- Always inspect BOTH `FLD_ZONE` and `ZONE_SUBTY` for Zone `X` polygons so `0.2 PCT ANNUAL CHANCE FLOOD HAZARD` (500-year) is never conflated with `AREA OF MINIMAL FLOOD HAZARD` or `AREA WITH REDUCED FLOOD RISK DUE TO LEVEE`.
- Coastal Zone `VE` polygons mark high-velocity storm wave hazards along South Padre Island, Boca Chica / Starbase, and Port Isabel.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-flood-zones/fema-nfhl-flood-zones.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `GFID` | `VARCHAR` | 0.0% | Source attribute `GFID` (VARCHAR; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DFIRM_ID` | `VARCHAR` | 0.0% | FEMA Digital Flood Insurance Rate Map study identifier (`48061C` = Cameron County, TX). |
| `VERSION_ID` | `VARCHAR` | 0.0% | Source attribute `VERSION_ID` (VARCHAR; publisher has not released a separate field definition). |
| `FLD_AR_ID` | `VARCHAR` | 0.0% | Source attribute `FLD_AR_ID` (VARCHAR; publisher has not released a separate field definition). |
| `STUDY_TYP` | `VARCHAR` | 0.0% | Source attribute `STUDY_TYP` (VARCHAR; publisher has not released a separate field definition). |
| `FLD_ZONE` | `VARCHAR` | 0.0% | FEMA flood zone designation (`VE` = coastal high-velocity wave 1% annual chance, `AE`/`A`/`AH`/`AO` = 1% annual chance SFHA, `X` = moderate or minimal hazard — always check `ZONE_SUBTY`). |
| `ZONE_SUBTY` | `VARCHAR` | 60.08% | FEMA flood zone subtype distinguishing `0.2 PCT ANNUAL CHANCE FLOOD HAZARD` (500-year), `AREA OF MINIMAL FLOOD HAZARD`, `FLOODWAY`, `1 PCT FUTURE CONDITIONS`, and `AREA WITH REDUCED FLOOD RISK DUE TO LEVEE`. |
| `SFHA_TF` | `VARCHAR` | 0.0% | Special Flood Hazard Area flag (`T` = mandatory federal flood insurance 1% annual chance zone, `F` = outside SFHA). |
| `STATIC_BFE` | `BIGINT` | 0.0% | Static Base Flood Elevation (feet; `-9999` indicates not applicable or variable BFE). |
| `V_DATUM` | `VARCHAR` | 74.71% | Vertical datum for Base Flood Elevation (typically `NAVD88`). |
| `DEPTH` | `BIGINT` | 0.0% | Flood depth in feet for Zone AO shallow sheet-flow flooding (`-9999` if not applicable). |
| `LEN_UNIT` | `VARCHAR` | 74.08% | Source attribute `LEN_UNIT` (VARCHAR; publisher has not released a separate field definition). |
| `VELOCITY` | `BIGINT` | 0.0% | Flood flow velocity in feet per second where mapped (`-9999` if not applicable). |
| `VEL_UNIT` | `INTEGER` | 100.0% | Source attribute `VEL_UNIT` (INTEGER; publisher has not released a separate field definition). |
| `AR_REVERT` | `INTEGER` | 100.0% | Source attribute `AR_REVERT` (INTEGER; publisher has not released a separate field definition). |
| `AR_SUBTRV` | `INTEGER` | 100.0% | Source attribute `AR_SUBTRV` (INTEGER; publisher has not released a separate field definition). |
| `BFE_REVERT` | `BIGINT` | 0.0% | Source attribute `BFE_REVERT` (BIGINT; publisher has not released a separate field definition). |
| `DEP_REVERT` | `BIGINT` | 0.0% | Source attribute `DEP_REVERT` (BIGINT; publisher has not released a separate field definition). |
| `DUAL_ZONE` | `INTEGER` | 100.0% | Source attribute `DUAL_ZONE` (INTEGER; publisher has not released a separate field definition). |
| `SOURCE_CIT` | `VARCHAR` | 0.0% | Source attribute `SOURCE_CIT` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE.STArea()` | `DOUBLE` | 0.0% | Source attribute `SHAPE.STArea()` (DOUBLE; publisher has not released a separate field definition). |
| `SHAPE.STLength()` | `DOUBLE` | 0.0% | Source attribute `SHAPE.STLength()` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Emergency Management Agency (FEMA)
- **Upstream source:** [https://msc.fema.gov/portal/home](https://msc.fema.gov/portal/home)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 1,578
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Data Quality & Optimization Notes

- **Sentinel cleanup:** Replaced FEMA `-9999` sentinel values with `NULL` across `STATIC_BFE`, `DEPTH`, `VELOCITY`, `BFE_REVERT`, and `DEP_REVERT` so aggregations and statistics reflect valid measurements only (399 valid `STATIC_BFE` values spanning 7–58 ft NAVD88).
- **Schema & storage optimization:** Dropped 4 all-null columns (`VEL_UNIT`, `AR_REVERT`, `AR_SUBTRV`, `DUAL_ZONE`) and 4 ArcGIS system columns; repacked with `1e-6°` precision, Hilbert sort, `float32` `bbox`, `ROW_GROUP_SIZE=1024`, and ZSTD-15.

