# City of Harlingen Subdivisions

**[Open in data browser](https://956maps.com/#/parcels-and-property/harlingen-subdivisions/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

102 recent platted subdivisions with FY approval, plat year, lot counts, and residential/commercial type.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/harlingen-subdivisions/harlingen-subdivisions.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `FYApproval` | `VARCHAR` | 5.88% | P&Z Approval FY (source field `FYApproval`). |
| `YearPZApproved` | `VARCHAR` | 30.39% | P&Z Approval Year (source field `YearPZApproved`). |
| `Year_Platted` | `DOUBLE` | 61.76% | Year Platted (source field `Year_Platted`). |
| `Type` | `VARCHAR` | 0.0% | Source attribute `Type` (VARCHAR; publisher has not released a separate field definition). |
| `Lots` | `DOUBLE` | 1.96% | Source attribute `Lots` (DOUBLE; publisher has not released a separate field definition). |
| `Note` | `VARCHAR` | 98.04% | Source attribute `Note` (VARCHAR; publisher has not released a separate field definition). |
| `Construction` | `VARCHAR` | 69.61% | Under Construction (2026) (source field `Construction`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen Planning & Development / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Subdivisions/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Subdivisions/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 102
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
