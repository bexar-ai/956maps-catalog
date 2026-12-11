# Cameron County Drainage Ditches Network

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-drainage-ditches/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

655 countywide drainage ditch polylines.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-drainage-ditches/cameron-drainage-ditches.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Drain_Dist` | `VARCHAR` | 4.73% | Source attribute `Drain_Dist` (VARCHAR; publisher has not released a separate field definition). |
| `Ditch_Name` | `VARCHAR` | 30.99% | Source attribute `Ditch_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Comm_Pct` | `VARCHAR` | 0.0% | Source attribute `Comm_Pct` (VARCHAR; publisher has not released a separate field definition). |
| `Type` | `VARCHAR` | 0.0% | Source attribute `Type` (VARCHAR; publisher has not released a separate field definition). |
| `Notes` | `INTEGER` | 100.0% | Source attribute `Notes` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CC_ALL_DRAIN_DITCHES_2014_polyline/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/CC_ALL_DRAIN_DITCHES_2014_polyline/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `655`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
