# Port of Brownsville / Brazos Island Harbor (BIH) Ship Channel

**[Open in data browser](https://956maps.com/#/transportation-and-borders/port-brownsville-ship-channel/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

17-mile Brownsville Ship Channel alignment for the Brazos Island Harbor Channel Improvement Project (52-ft deepening project; layer 0, layer 1 provides channel segments).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/port-brownsville-ship-channel/port-brownsville-ship-channel.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `channelLin` | `VARCHAR` | 0.0% | Source attribute `channelLin` (VARCHAR; publisher has not released a separate field definition). |
| `Channel_Co` | `VARCHAR` | 0.0% | Source attribute `Channel_Co` (VARCHAR; publisher has not released a separate field definition). |
| `Station_te` | `INTEGER` | 100.0% | Source attribute `Station_te` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE_Leng` | `DOUBLE` | 0.0% | Source attribute `SHAPE_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers Galveston District
- **Upstream source:** [https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/0](https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `2`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
