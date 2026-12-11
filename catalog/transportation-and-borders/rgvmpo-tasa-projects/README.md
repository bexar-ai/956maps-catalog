# RGVMPO Transportation Alternatives (TASA) Bike & Ped Projects

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-tasa-projects/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

15 federally funded TASA active transportation projects (9 in Cameron County).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-tasa-projects/rgvmpo-tasa-projects.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Source attribute `Shape_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `Project_Na` | `VARCHAR` | 0.0% | Source attribute `Project_Na` (VARCHAR; publisher has not released a separate field definition). |
| `Project_Sp` | `VARCHAR` | 0.0% | Source attribute `Project_Sp` (VARCHAR; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `CSJ` | `VARCHAR` | 0.0% | Source attribute `CSJ` (VARCHAR; publisher has not released a separate field definition). |
| `Type_of_Pr` | `VARCHAR` | 0.0% | Source attribute `Type_of_Pr` (VARCHAR; publisher has not released a separate field definition). |
| `Federal_Aw` | `BIGINT` | 0.0% | Source attribute `Federal_Aw` (BIGINT; publisher has not released a separate field definition). |
| `RGVMPO_TAS` | `VARCHAR` | 0.0% | Source attribute `RGVMPO_TAS` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `LabelNumbers` | `VARCHAR` | 0.0% | Source attribute `LabelNumbers` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/RGVMPO_TASA_Projects_shp/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/RGVMPO_TASA_Projects_shp/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `9`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
