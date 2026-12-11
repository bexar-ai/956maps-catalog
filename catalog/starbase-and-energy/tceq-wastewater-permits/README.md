# TCEQ Industrial & Municipal Wastewater Permits (SpaceX Starbase, Rio Grande LNG & WWTPs)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/tceq-wastewater-permits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Geocoded Texas Commission on Environmental Quality (TCEQ) individual industrial/municipal wastewater permits (`7fq8-wig2`, including Starbase Launch Pad Site, Rio Grande LNG, Port Isabel WWTP, Southmost Regional Water Authority) combined with TCEQ Water Quality General Permits (`6pm5-am5m`) in Cameron County, distinguished by `permit_program` (`individual` vs `general`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/tceq-wastewater-permits/tceq-wastewater-permits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `permit_number` | `VARCHAR` | 0.0% | TCEQ water quality permit identifier (e.g., `WQ0005462000`, `TXR...`). |
| `permit_program` | `VARCHAR` | 0.0% | TCEQ program class: `individual` (7fq8-wig2) or `general` (6pm5-am5m). |
| `authorization_type` | `VARCHAR` | 0.0% | Source attribute `authorization_type` (VARCHAR; publisher has not released a separate field definition). |
| `permit_status` | `VARCHAR` | 0.0% | Source attribute `permit_status` (VARCHAR; publisher has not released a separate field definition). |
| `start_date` | `TIMESTAMP WITH TIME ZONE` | 5.21% | Source attribute `start_date` (VARCHAR; publisher has not released a separate field definition). |
| `cn` | `VARCHAR` | 0.0% | TCEQ Customer Reference Number (`CN...`). |
| `permittee_name` | `VARCHAR` | 0.0% | Source attribute `permittee_name` (VARCHAR; publisher has not released a separate field definition). |
| `rn` | `VARCHAR` | 0.0% | TCEQ Regulated Entity Number (`RN...`), joinable across TCEQ compliance datasets. |
| `site_name` | `VARCHAR` | 0.0% | Source attribute `site_name` (VARCHAR; publisher has not released a separate field definition). |
| `site_address` | `VARCHAR` | 22.92% | Source attribute `site_address` (VARCHAR; publisher has not released a separate field definition). |
| `site_city` | `VARCHAR` | 22.92% | Source attribute `site_city` (VARCHAR; publisher has not released a separate field definition). |
| `site_state` | `VARCHAR` | 22.92% | Source attribute `site_state` (VARCHAR; publisher has not released a separate field definition). |
| `site_zip` | `VARCHAR` | 22.92% | Source attribute `site_zip` (VARCHAR; publisher has not released a separate field definition). |
| `nearest_city` | `VARCHAR` | 1.56% | Source attribute `nearest_city` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `latitude` | `DOUBLE` | 0.0% | Source attribute `latitude` (DOUBLE; publisher has not released a separate field definition). |
| `longitude` | `DOUBLE` | 0.0% | Source attribute `longitude` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- `start_date` was parsed from text to `DATE` with 6 upstream placeholder rows (`1800-01-01`) mapped to `NULL`.

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/dataset/Wastewater-Individual-Permits/7fq8-wig2](https://data.texas.gov/dataset/Wastewater-Individual-Permits/7fq8-wig2)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `192`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
