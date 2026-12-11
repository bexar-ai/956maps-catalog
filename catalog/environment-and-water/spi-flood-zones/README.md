# City of South Padre Island Coastal FEMA Flood Hazard Zones

**[Open in data browser](https://956maps.com/#/environment-and-water/spi-flood-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

171 coastal flood hazard polygons (VE/AE zones) for South Padre Island (Map10_15_2_WFL1 layer 10).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-flood-zones/spi-flood-zones.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DFIRM_ID` | `VARCHAR` | 0.0% | Source attribute `DFIRM_ID` (VARCHAR; publisher has not released a separate field definition). |
| `FLD_ZONE` | `VARCHAR` | 0.0% | Source attribute `FLD_ZONE` (VARCHAR; publisher has not released a separate field definition). |
| `V_DATUM` | `VARCHAR` | 0.0% | Source attribute `V_DATUM` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of South Padre Island GIS / FEMA
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map10_15_2_WFL1/FeatureServer/10](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map10_15_2_WFL1/FeatureServer/10)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `171`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
