# Harlingen WaterWorks System (HWWS) Water Mains

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/harlingen-hwws-water-mains/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

18,282 potable water main line segments with pipe material and diameter (HWWS_Features layer 4).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-hwws-water-mains/harlingen-hwws-water-mains.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `MATERIAL` | `VARCHAR` | 0.01% | Source attribute `MATERIAL` (VARCHAR; publisher has not released a separate field definition). |
| `DIAMETER` | `DOUBLE` | 0.0% | Source attribute `DIAMETER` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Harlingen WaterWorks System / City of Harlingen GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HWWS_Features/FeatureServer/4](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HWWS_Features/FeatureServer/4)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 18,282
- **PMTiles zoom range:** z8–z15
- **Mirror sync timestamp:** See `updated` in `collection.json`.
