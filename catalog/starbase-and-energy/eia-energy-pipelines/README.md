# EIA Interstate & Intrastate Natural Gas and Petroleum Pipelines (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/eia-energy-pipelines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Combined EIA interstate/intrastate natural gas transmission pipelines and petroleum product pipelines traversing Cameron County, tagged by `pipeline_commodity` (`natural_gas` vs `petroleum_products`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-pipelines/eia-energy-pipelines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Feature ID (source field `FID`). |
| `TYPEPIPE` | `VARCHAR` | 4.17% | Type of Pipe (source field `TYPEPIPE`). |
| `Operator` | `VARCHAR` | 0.0% | Pipeline system operator company. |
| `Status` | `VARCHAR` | 4.17% | Operational Status (source field `Status`). |
| `Shape_Leng` | `DOUBLE` | 0.0% | Shape Length (source field `Shape_Leng`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Length`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `pipeline_commodity` | `VARCHAR` | 0.0% | Unified pipeline class (`natural_gas` or `petroleum_products`). |
| `Pipename` | `VARCHAR` | 95.83% | Petroleum Product Pipeline Name (source field `Pipename`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Energy Information Administration (EIA) via HIFLD Geoplatform
- **Upstream source:** [https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Natural_Gas_Interstate_and_Intrastate_Pipelines_1/FeatureServer/0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Natural_Gas_Interstate_and_Intrastate_Pipelines_1/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `72`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
