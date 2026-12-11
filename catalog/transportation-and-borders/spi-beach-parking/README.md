# City of South Padre Island Public Beach Parking

**[Open in data browser](https://956maps.com/#/transportation-and-borders/spi-beach-parking/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

27 public beach parking locations along SPI (SPI_Beach_Accesses_WFL1 layer 11).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/spi-beach-parking/spi-beach-parking.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Access` | `VARCHAR` | 0.0% | Source attribute `Access` (VARCHAR; publisher has not released a separate field definition). |
| `Spaces` | `DOUBLE` | 7.41% | Notes (source field `Spaces`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of South Padre Island Shoreline Department / GIS
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/11](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/11)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 27
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
