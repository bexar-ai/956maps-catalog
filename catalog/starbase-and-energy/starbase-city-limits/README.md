# City of Starbase, TX Municipal Boundary (Incorporated May 2025)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/starbase-city-limits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Proposed City of Starbase municipal boundary polygon imported from Cameron County's AutoCAD survey (`SUR 24.021 TO 9 Proposed City Limits of Starbase.dwg`, 3.74 km²). For official federal/Census statistical joins, compare with `census-starbase-boundary-2026` (4.09 km²).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/starbase-city-limits/starbase-city-limits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DocName` | `VARCHAR` | 0.0% | Upstream AutoCAD survey drawing name (`SUR 24.021 TO 9 Proposed City Limits of Starbase.dwg`). |
| `DocUpdate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Upstream CAD drawing update timestamp (UTC). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- This polygon is Cameron County's AutoCAD survey import (`SUR 24.021 TO 9 Proposed City Limits of Starbase.dwg`). 42 AutoCAD entity/workstation columns (including local path `DocPath`) were stripped.
- Boundary differs materially from the official U.S. Census TIGERweb municipal boundary in `census-starbase-boundary-2026`: this county CAD survey covers **3.74 km²** vs Census **4.09 km²** (`AREALAND` 3.90 km² + `AREAWATER` 0.19 km²), with a **1.03 km² symmetric difference** (25% of Census area). Prefer `census-starbase-boundary-2026` for official federal/Census statistical joins.

## License & Provenance

- **Producer:** Cameron County Department of Transportation / GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/Space_X_City_Limits/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/Space_X_City_Limits/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
