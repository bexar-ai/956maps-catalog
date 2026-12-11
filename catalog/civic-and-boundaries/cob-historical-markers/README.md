# City of Brownsville Historical Markers

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-historical-markers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

77 historical marker point locations across Brownsville (updated Sept 2025).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-historical-markers/cob-historical-markers.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `ATLAS_NUM` | `BIGINT` | 0.0% | Source attribute `ATLAS_NUM` (BIGINT; publisher has not released a separate field definition). |
| `PROJ_X` | `DOUBLE` | 0.0% | Source attribute `PROJ_X` (DOUBLE; publisher has not released a separate field definition). |
| `PROJ_Y` | `DOUBLE` | 0.0% | Source attribute `PROJ_Y` (DOUBLE; publisher has not released a separate field definition). |
| `MarkerNum` | `DOUBLE` | 1.3% | Source attribute `MarkerNum` (DOUBLE; publisher has not released a separate field definition). |
| `last_edited_date` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `last_edited_date` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Historical_Markers/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Historical_Markers/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 77
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
