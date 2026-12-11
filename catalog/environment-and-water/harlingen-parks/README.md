# City of Harlingen Parks

**[Open in data browser](https://956maps.com/#/environment-and-water/harlingen-parks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

24 municipal park polygons (Harlingen_Parks_Trails layer 1).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/harlingen-parks/harlingen-parks.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `City_Parks` | `VARCHAR` | 0.0% | Source attribute `City_Parks` (VARCHAR; publisher has not released a separate field definition). |
| `Area` | `DOUBLE` | 0.0% | Source attribute `Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Parks_Trails/FeatureServer/1](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Parks_Trails/FeatureServer/1)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 24
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
