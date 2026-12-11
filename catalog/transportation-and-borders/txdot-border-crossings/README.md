# TxDOT International Border Crossings (Cameron County Ports of Entry)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-border-crossings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

28 Texas-Mexico ports of entry (4 in Cameron County: Gateway, B&M, Veterans International Bridges in Brownsville, and Free Trade International Bridge at Los Indios; OWNER is public bridge authority).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-border-crossings/txdot-border-crossings.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `XING_NM` | `VARCHAR` | 0.0% | Crossing (source field `XING_NM`). |
| `REGN_NM` | `VARCHAR` | 0.0% | Region (source field `REGN_NM`). |
| `LAT` | `DOUBLE` | 0.0% | Latitude (source field `LAT`). |
| `LONG` | `DOUBLE` | 0.0% | Longitude (source field `LONG`). |
| `CROSS_NM` | `VARCHAR` | 0.0% | Crossing (Old) (source field `CROSS_NM`). |
| `RPT_STAT` | `VARCHAR` | 0.0% | Reporting Status (source field `RPT_STAT`). |
| `CRS_TYPE` | `VARCHAR` | 0.0% | Crossing Type (source field `CRS_TYPE`). |
| `OWNER` | `VARCHAR` | 0.0% | Owner (source field `OWNER`). |
| `OPRTR` | `VARCHAR` | 0.0% | Operator (source field `OPRTR`). |
| `JURIS_TYPE` | `VARCHAR` | 0.0% | Jurisdiction (source field `JURIS_TYPE`). |
| `PED` | `BIGINT` | 0.0% | Pedestrian (source field `PED`). |
| `VEH_COML` | `BIGINT` | 0.0% | Commercial (source field `VEH_COML`). |
| `VEH_CAR` | `BIGINT` | 0.0% | Car (source field `VEH_CAR`). |
| `RR_BRDGE` | `BIGINT` | 0.0% | Rail Bridge (source field `RR_BRDGE`). |
| `TOLL_BRDGE` | `BIGINT` | 0.0% | Toll (source field `TOLL_BRDGE`). |
| `CMNT` | `INTEGER` | 100.0% | Comment (source field `CMNT`). |
| `ST_ADDR` | `VARCHAR` | 0.0% | Street Address (source field `ST_ADDR`). |
| `TX_STATE_HOUSE` | `BIGINT` | 0.0% | Texas House District (source field `TX_STATE_HOUSE`). |
| `TX_STATE_SEN` | `BIGINT` | 0.0% | Texas Senate District (source field `TX_STATE_SEN`). |
| `CONGL_DIST` | `BIGINT` | 0.0% | Congressional District (source field `CONGL_DIST`). |
| `OPR_HRS` | `VARCHAR` | 0.0% | Hours of Operation (source field `OPR_HRS`). |
| `TOLL_FEE` | `VARCHAR` | 0.0% | Toll Fee (source field `TOLL_FEE`). |
| `URL` | `VARCHAR` | 0.0% | Website (source field `URL`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation
- **Upstream source:** [https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/TxDOT_Border_Crossings/FeatureServer/0](https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/TxDOT_Border_Crossings/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
