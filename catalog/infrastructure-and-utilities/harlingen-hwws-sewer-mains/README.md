# Harlingen WaterWorks System (HWWS) Sanitary Sewer Gravity Mains

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/harlingen-hwws-sewer-mains/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

6,144 sanitary gravity sewer mains with material, diameter, invert elevations, and slope (HWWS_Features layer 3).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-hwws-sewer-mains/harlingen-hwws-sewer-mains.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `MATERIAL` | `VARCHAR` | 0.0% | Source attribute `MATERIAL` (VARCHAR; publisher has not released a separate field definition). |
| `DIAMETER` | `BIGINT` | 0.0% | Source attribute `DIAMETER` (BIGINT; publisher has not released a separate field definition). |
| `DSINVERT` | `DOUBLE` | 0.0% | Source attribute `DSINVERT` (DOUBLE; publisher has not released a separate field definition). |
| `USINVERT` | `DOUBLE` | 0.0% | Source attribute `USINVERT` (DOUBLE; publisher has not released a separate field definition). |
| `SLOPE` | `DOUBLE` | 0.0% | Source attribute `SLOPE` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Harlingen WaterWorks System / City of Harlingen GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HWWS_Features/FeatureServer/3](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/HWWS_Features/FeatureServer/3)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 6,144
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
