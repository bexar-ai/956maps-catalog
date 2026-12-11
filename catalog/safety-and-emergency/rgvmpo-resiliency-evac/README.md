# RGVMPO Hurricane Evacuation Routes

**[Open in data browser](https://956maps.com/#/safety-and-emergency/rgvmpo-resiliency-evac/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

19 designated regional hurricane evacuation corridors (12 in Cameron County; layer 15 of 36-layer Resiliency service).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-resiliency-evac/rgvmpo-resiliency-evac.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `BIGINT` | 0.0% | OBJECTID (source field `OBJECTID_1`). |
| `RTE_RB_NM` | `VARCHAR` | 0.0% | Source attribute `RTE_RB_NM` (VARCHAR; publisher has not released a separate field definition). |
| `ROUTE_TYPE` | `VARCHAR` | 0.0% | Source attribute `ROUTE_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE_Leng` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Longitude` | `BIGINT` | 0.0% | Source attribute `Longitude` (BIGINT; publisher has not released a separate field definition). |
| `Latitude` | `BIGINT` | 0.0% | Source attribute `Latitude` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / TxDOT
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/StoryMap_for_Identifying_a_Resilient_Transportation_System_WFL1/FeatureServer/15](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/StoryMap_for_Identifying_a_Resilient_Transportation_System_WFL1/FeatureServer/15)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `12`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
