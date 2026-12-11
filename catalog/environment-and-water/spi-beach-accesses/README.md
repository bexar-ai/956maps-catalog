# City of South Padre Island Public Beach Accesses

**[Open in data browser](https://956maps.com/#/environment-and-water/spi-beach-accesses/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

28 public beach access points along SPI (SPI_Beach_Accesses_WFL1 layer 0; sibling layers 1-12 cover boat ramps, restrooms, rinse stations, ADA paths, bus stops, parking).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-beach-accesses/spi-beach-accesses.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Access` | `VARCHAR` | 0.0% | Source attribute `Access` (VARCHAR; publisher has not released a separate field definition). |
| `Includes` | `VARCHAR` | 3.57% | Notes (source field `Includes`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of South Padre Island Shoreline Department / GIS
- **Upstream source:** [https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/0](https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/SPI_Beach_Accesses_WFL1/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 28
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
