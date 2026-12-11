# City of South Padre Island City Limits

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/spi-city-limits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official SPI corporate city limits boundary (Map11_04__5_WFL1 layer 7).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/spi-city-limits/spi-city-limits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of South Padre Island GIS
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map11_04__5_WFL1/FeatureServer/7](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map11_04__5_WFL1/FeatureServer/7)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 1
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
