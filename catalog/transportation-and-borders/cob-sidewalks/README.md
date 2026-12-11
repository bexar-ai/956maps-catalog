# City of Brownsville Sidewalk Network

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-sidewalks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

16,421 sidewalk centerline segments from Brownsville Sidewalk & Trail Master Plan (Developer_Map_Ver02_WFL1 layer 10).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-sidewalks/cob-sidewalks.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ASSETID` | `BIGINT` | 0.0% | Source attribute `ASSETID` (BIGINT; publisher has not released a separate field definition). |
| `IMAGE_` | `VARCHAR` | 0.0% | Source attribute `IMAGE_` (VARCHAR; publisher has not released a separate field definition). |
| `STREET` | `VARCHAR` | 0.17% | Source attribute `STREET` (VARCHAR; publisher has not released a separate field definition). |
| `CONDITION` | `VARCHAR` | 0.0% | Source attribute `CONDITION` (VARCHAR; publisher has not released a separate field definition). |
| `COMMENT_` | `VARCHAR` | 77.67% | Source attribute `COMMENT_` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.0% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `HYPERLINK` | `VARCHAR` | 0.0% | Source attribute `HYPERLINK` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Developer_Map_Ver02_WFL1/FeatureServer/10](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Developer_Map_Ver02_WFL1/FeatureServer/10)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 16,421
- **PMTiles zoom range:** z8–z13
- **Mirror sync timestamp:** See `updated` in `collection.json`.
