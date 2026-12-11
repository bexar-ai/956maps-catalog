# HUD Assisted Multifamily, Insured Multifamily, Public Housing & PHAs (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-assisted-housing-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Unified federal HUD subsidized housing property inventory for Cameron County, Texas, combining Multifamily Assisted properties, HUD Insured Multifamily properties, Public Housing Developments, and Public Housing Authorities (Brownsville, Harlingen, San Benito, Port Isabel, Los Fresnos, La Feria). Personal director/on-site contact PII stripped.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-assisted-housing-cameron/hud-assisted-housing-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `hud_program` | `VARCHAR` | 0.0% | Source attribute `hud_program` (VARCHAR; publisher has not released a separate field definition). |
| `property_id` | `VARCHAR` | 0.0% | Source attribute `property_id` (VARCHAR; publisher has not released a separate field definition). |
| `property_name` | `VARCHAR` | 0.0% | Source attribute `property_name` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 38.36% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `zip_code` | `VARCHAR` | 0.0% | Source attribute `zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `total_units` | `INTEGER` | 0.0% | Source attribute `total_units` (INTEGER; publisher has not released a separate field definition). |
| `assisted_units` | `INTEGER` | 0.0% | Source attribute `assisted_units` (INTEGER; publisher has not released a separate field definition). |
| `program_type` | `VARCHAR` | 38.36% | Source attribute `program_type` (VARCHAR; publisher has not released a separate field definition). |
| `geoid_tract` | `VARCHAR` | 0.0% | Source attribute `geoid_tract` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Department of Housing and Urban Development (HUD)
- **Upstream source:** [https://hudgis-hud.opendata.arcgis.com/](https://hudgis-hud.opendata.arcgis.com/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
