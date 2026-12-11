# City of Brownsville Road Centerlines

**[Open in data browser](https://956maps.com/#/transportation-and-borders/cob-road-centerlines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

8,579 Brownsville street centerlines (updated Nov 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/cob-road-centerlines/cob-road-centerlines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 1.8% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `SPECIAL_NM` | `VARCHAR` | 96.71% | Source attribute `SPECIAL_NM` (VARCHAR; publisher has not released a separate field definition). |
| `DIR` | `VARCHAR` | 83.12% | Source attribute `DIR` (VARCHAR; publisher has not released a separate field definition). |
| `UNIQUE_NM` | `VARCHAR` | 3.21% | Source attribute `UNIQUE_NM` (VARCHAR; publisher has not released a separate field definition). |
| `SUFFIX` | `VARCHAR` | 11.18% | Source attribute `SUFFIX` (VARCHAR; publisher has not released a separate field definition). |
| `LEFT_LOW` | `BIGINT` | 0.0% | Source attribute `LEFT_LOW` (BIGINT; publisher has not released a separate field definition). |
| `LEFT_HIGH` | `BIGINT` | 0.0% | Source attribute `LEFT_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `RIGHT_LOW` | `BIGINT` | 0.0% | Source attribute `RIGHT_LOW` (BIGINT; publisher has not released a separate field definition). |
| `RIGHT_HIGH` | `BIGINT` | 0.01% | Source attribute `RIGHT_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `FP_STATUS` | `VARCHAR` | 95.43% | Source attribute `FP_STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 98.86% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `ADJUSTED` | `VARCHAR` | 4.8% | Source attribute `ADJUSTED` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH` | `DOUBLE` | 0.0% | Source attribute `LENGTH` (DOUBLE; publisher has not released a separate field definition). |
| `T_ADDRESS` | `BIGINT` | 0.0% | Source attribute `T_ADDRESS` (BIGINT; publisher has not released a separate field definition). |
| `STREET_USE` | `VARCHAR` | 7.83% | Source attribute `STREET_USE` (VARCHAR; publisher has not released a separate field definition). |
| `ALIAS` | `VARCHAR` | 3.15% | Source attribute `ALIAS` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream address-range sentinel `RIGHT_HIGH = 999999` was nulled, whitespace-only strings were converted to `NULL`, and internal editor columns (`Creator`/`Editor`) were dropped.

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Road_Centerlines_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Road_Centerlines_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 8,579
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.
