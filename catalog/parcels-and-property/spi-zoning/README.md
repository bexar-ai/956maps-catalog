# City of South Padre Island Official Zoning Districts

**[Open in data browser](https://956maps.com/#/parcels-and-property/spi-zoning/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

308 official SPI zoning district polygons with Municode ordinance links (Map10_15_2_WFL1 layer 5).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/spi-zoning/spi-zoning.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Layer` | `VARCHAR` | 0.0% | ZONE (source field `Layer`). |
| `RefName` | `INTEGER` | 100.0% | Source attribute `RefName` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `Link` | `VARCHAR` | 0.0% | Link to Ord/PBEDC (source field `Link`). |
| `ZoneDist` | `VARCHAR` | 0.0% | Source attribute `ZoneDist` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of South Padre Island GIS
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map10_15_2_WFL1/FeatureServer/5](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map10_15_2_WFL1/FeatureServer/5)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 308
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
