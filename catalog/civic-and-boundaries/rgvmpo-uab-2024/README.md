# RGVMPO 2024 Adjusted Urbanized Area Boundaries (UAB)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/rgvmpo-uab-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

6 adjusted urbanized area polygons across RGV (5 intersecting Cameron County: Brownsville, Harlingen, etc., layer 27).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-uab-2024/rgvmpo-uab-2024.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `UZA_NM` | `VARCHAR` | 0.0% | Source attribute `UZA_NM` (VARCHAR; publisher has not released a separate field definition). |
| `UZA_NBR` | `BIGINT` | 0.0% | Source attribute `UZA_NBR` (BIGINT; publisher has not released a separate field definition). |
| `FIPS_UZA_C` | `VARCHAR` | 0.0% | Source attribute `FIPS_UZA_C` (VARCHAR; publisher has not released a separate field definition). |
| `UZA_TYPE` | `VARCHAR` | 0.0% | Source attribute `UZA_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `POP2020` | `BIGINT` | 0.0% | Source attribute `POP2020` (BIGINT; publisher has not released a separate field definition). |
| `GID` | `VARCHAR` | 0.0% | Source attribute `GID` (VARCHAR; publisher has not released a separate field definition). |
| `UZA_TYPE_C` | `VARCHAR` | 0.0% | Source attribute `UZA_TYPE_C` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / U.S. Census / TxDOT
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_RGV_UAB/FeatureServer/27](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_RGV_UAB/FeatureServer/27)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
