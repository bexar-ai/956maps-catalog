# TCEQ Aggregate Production Operations (Sand, Gravel & Caliche Quarries — Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-aggregate-quarries/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Geocoded TCEQ Aggregate Production Operation (APO) sand, gravel, and caliche quarry registrations in Cameron County with disturbed acreage and material type (mailing addresses stripped).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-aggregate-quarries/tceq-aggregate-quarries.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `registration` | `VARCHAR` | 0.0% | Source attribute `registration` (VARCHAR; publisher has not released a separate field definition). |
| `registration_status` | `VARCHAR` | 0.0% | Source attribute `registration_status` (VARCHAR; publisher has not released a separate field definition). |
| `customer_number` | `VARCHAR` | 0.0% | Source attribute `customer_number` (VARCHAR; publisher has not released a separate field definition). |
| `customer_name` | `VARCHAR` | 0.0% | Source attribute `customer_name` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_number` | `VARCHAR` | 0.0% | Source attribute `regulated_number` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_entity_name` | `VARCHAR` | 0.0% | Source attribute `regulated_entity_name` (VARCHAR; publisher has not released a separate field definition). |
| `site_name` | `VARCHAR` | 0.0% | Source attribute `site_name` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `site_latitude` | `DOUBLE` | 0.0% | Source attribute `site_latitude` (DOUBLE; publisher has not released a separate field definition). |
| `site_longitude` | `DOUBLE` | 0.0% | Source attribute `site_longitude` (DOUBLE; publisher has not released a separate field definition). |
| `site_address_description` | `VARCHAR` | 0.0% | Source attribute `site_address_description` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `organization_name` | `VARCHAR` | 0.0% | Source attribute `organization_name` (VARCHAR; publisher has not released a separate field definition). |
| `registration_start_date` | `VARCHAR` | 0.0% | Source attribute `registration_start_date` (VARCHAR; publisher has not released a separate field definition). |
| `last_application_submitted` | `VARCHAR` | 0.0% | Source attribute `last_application_submitted` (VARCHAR; publisher has not released a separate field definition). |
| `last_application_type` | `VARCHAR` | 0.0% | Source attribute `last_application_type` (VARCHAR; publisher has not released a separate field definition). |
| `last_applicaiton_status` | `VARCHAR` | 0.0% | Source attribute `last_applicaiton_status` (VARCHAR; publisher has not released a separate field definition). |
| `last_application_status_date` | `VARCHAR` | 0.0% | Source attribute `last_application_status_date` (VARCHAR; publisher has not released a separate field definition). |
| `current_expiration_date` | `VARCHAR` | 0.0% | Source attribute `current_expiration_date` (VARCHAR; publisher has not released a separate field definition). |
| `material_type` | `VARCHAR` | 0.0% | Source attribute `material_type` (VARCHAR; publisher has not released a separate field definition). |
| `area_disturbed` | `VARCHAR` | 0.0% | Source attribute `area_disturbed` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/9ixa-7k3m](https://data.texas.gov/resource/9ixa-7k3m)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `8`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
