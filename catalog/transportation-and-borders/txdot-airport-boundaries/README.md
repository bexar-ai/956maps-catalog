# TxDOT Airport Boundaries (BRO, HRL Valley International, PIL)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-airport-boundaries/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

192 Texas airport boundary polygons (4 in Cameron County: Brownsville/SPI Intl BRO, Valley Intl HRL, Port Isabel-Cameron County PIL, Southmost).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-airport-boundaries/txdot-airport-boundaries.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `GID` | `BIGINT` | 0.0% | Geometry ID (source field `GID`). |
| `ARPRT_NM` | `VARCHAR` | 0.0% | Airport Name (source field `ARPRT_NM`). |
| `FAA_CD` | `VARCHAR` | 25.0% | Federal Aviation Administration Code (source field `FAA_CD`). |
| `ARPT_TYP` | `VARCHAR` | 0.0% | Airport Type (source field `ARPT_TYP`). |
| `CNTY_NBR` | `BIGINT` | 0.0% | County Number (source field `CNTY_NBR`). |
| `DIST_NBR` | `BIGINT` | 0.0% | District Number (source field `DIST_NBR`). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation Aviation Division
- **Upstream source:** [https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Texas_Airport_Boundaries/FeatureServer/0](https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Texas_Airport_Boundaries/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `4`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
