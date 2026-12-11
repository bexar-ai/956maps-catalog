# City of Brownsville Bicycle Facilities

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-bike-facilities/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

119 on- and off-street bicycle facilities with protected/buffered flags, widths, and construction dates.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-bike-facilities/cob-bike-facilities.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE` | `BIGINT` | 0.0% | Source attribute `TYPE` (BIGINT; publisher has not released a separate field definition). |
| `PROTECTED` | `BIGINT` | 0.0% | Source attribute `PROTECTED` (BIGINT; publisher has not released a separate field definition). |
| `WIDTH` | `BIGINT` | 0.0% | Source attribute `WIDTH` (BIGINT; publisher has not released a separate field definition). |
| `STREETONOF` | `BIGINT` | 0.0% | Source attribute `STREETONOF` (BIGINT; publisher has not released a separate field definition). |
| `Comments` | `VARCHAR` | 98.32% | Source attribute `Comments` (VARCHAR; publisher has not released a separate field definition). |
| `DIRECTION` | `VARCHAR` | 3.36% | Source attribute `DIRECTION` (VARCHAR; publisher has not released a separate field definition). |
| `Length` | `DOUBLE` | 0.0% | Source attribute `Length` (DOUBLE; publisher has not released a separate field definition). |
| `BUFFERED` | `BIGINT` | 0.0% | Source attribute `BUFFERED` (BIGINT; publisher has not released a separate field definition). |
| `Date_Const` | `TIMESTAMP WITH TIME ZONE` | 99.16% | Source attribute `Date_Const` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `StreetType` | `INTEGER` | 100.0% | Source attribute `StreetType` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/2022_Bicycle__Sidewalk__and_Trails_Map_WFL1/FeatureServer/1](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/2022_Bicycle__Sidewalk__and_Trails_Map_WFL1/FeatureServer/1)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 119
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.
