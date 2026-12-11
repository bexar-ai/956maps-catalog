# City of Harlingen Stormwater Detention Ponds

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/harlingen-detention-ponds/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

14 municipal stormwater detention pond polygons (Storm_Drain layer 9).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-detention-ponds/harlingen-detention-ponds.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen Engineering / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Storm_Drain/FeatureServer/9](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Storm_Drain/FeatureServer/9)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 14
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
