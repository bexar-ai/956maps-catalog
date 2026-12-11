# TCEQ Sanitary Sewer Overflow (SSO) Incidents (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-sanitary-sewer-overflows/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TCEQ reported Sanitary Sewer Overflow (SSO) unauthorized discharge events in Cameron County with spill volume, cause, source, receiving water body, and regulated entity numbers.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-sanitary-sewer-overflows/tceq-sanitary-sewer-overflows.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `incident_number` | `VARCHAR` | 0.0% | Source attribute `incident_number` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_entity_number` | `VARCHAR` | 0.0% | Source attribute `regulated_entity_number` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_entity_name` | `VARCHAR` | 0.0% | Source attribute `regulated_entity_name` (VARCHAR; publisher has not released a separate field definition). |
| `material_type` | `VARCHAR` | 0.64% | Source attribute `material_type` (VARCHAR; publisher has not released a separate field definition). |
| `amount` | `DOUBLE` | 0.64% | Source attribute `amount` (DOUBLE; publisher has not released a separate field definition). |
| `amount_unit` | `VARCHAR` | 0.64% | Source attribute `amount_unit` (VARCHAR; publisher has not released a separate field definition). |
| `start_date` | `VARCHAR` | 0.0% | Source attribute `start_date` (VARCHAR; publisher has not released a separate field definition). |
| `end_date` | `VARCHAR` | 24.44% | Source attribute `end_date` (VARCHAR; publisher has not released a separate field definition). |
| `received_date` | `VARCHAR` | 0.0% | Source attribute `received_date` (VARCHAR; publisher has not released a separate field definition). |
| `status_code` | `VARCHAR` | 0.0% | Source attribute `status_code` (VARCHAR; publisher has not released a separate field definition). |
| `tceq_region` | `VARCHAR` | 0.0% | Source attribute `tceq_region` (VARCHAR; publisher has not released a separate field definition). |
| `list_of_permits` | `VARCHAR` | 0.64% | Source attribute `list_of_permits` (VARCHAR; publisher has not released a separate field definition). |
| `source` | `VARCHAR` | 0.32% | Source attribute `source` (VARCHAR; publisher has not released a separate field definition). |
| `cause` | `VARCHAR` | 0.32% | Source attribute `cause` (VARCHAR; publisher has not released a separate field definition). |
| `receiving_water_body` | `VARCHAR` | 0.0% | Source attribute `receiving_water_body` (VARCHAR; publisher has not released a separate field definition). |
| `river_segment` | `VARCHAR` | 0.0% | Source attribute `river_segment` (VARCHAR; publisher has not released a separate field definition). |
| `customer_number` | `VARCHAR` | 0.0% | Source attribute `customer_number` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `incident_description` | `VARCHAR` | 17.36% | Source attribute `incident_description` (VARCHAR; publisher has not released a separate field definition). |
| `incident_action` | `VARCHAR` | 99.04% | Source attribute `incident_action` (VARCHAR; publisher has not released a separate field definition). |
| `incident_comment` | `VARCHAR` | 99.04% | Source attribute `incident_comment` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/8kc5-95uk](https://data.texas.gov/resource/8kc5-95uk)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `311`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
