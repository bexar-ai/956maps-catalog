# City of Harlingen Fire Stations

**[Open in data browser](https://956maps.com/#/safety-and-emergency/harlingen-fire-stations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

7 Harlingen Fire Department station locations.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/harlingen-fire-stations/harlingen-fire-stations.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `FH_Add` | `VARCHAR` | 0.0% | Source attribute `FH_Add` (VARCHAR; publisher has not released a separate field definition). |
| `Status` | `VARCHAR` | 0.0% | Source attribute `Status` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Harlingen Fire Department / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Fire_Stations/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Harlingen_Fire_Stations/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 7
- **PMTiles zoom range:** z8–z8
- **Mirror sync timestamp:** See `updated` in `collection.json`.
