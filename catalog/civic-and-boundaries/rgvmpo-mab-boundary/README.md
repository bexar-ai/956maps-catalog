# RGVMPO Metropolitan Area Boundary (MAB)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/rgvmpo-mab-boundary/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official RGVMPO Metropolitan Area Boundary polygon (layer 13).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-mab-boundary/rgvmpo-mab-boundary.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `ETL_JOB_ID` | `BIGINT` | 0.0% | Source attribute `ETL_JOB_ID` (BIGINT; publisher has not released a separate field definition). |
| `MPO_NBR` | `VARCHAR` | 0.0% | Source attribute `MPO_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `MPO_NM` | `VARCHAR` | 0.0% | Source attribute `MPO_NM` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Sq_mi` | `DOUBLE` | 0.0% | Source attribute `Sq_mi` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/RGV_MAB/FeatureServer/13](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/RGV_MAB/FeatureServer/13)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
