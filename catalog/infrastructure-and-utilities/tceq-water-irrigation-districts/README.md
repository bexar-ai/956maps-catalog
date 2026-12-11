# TCEQ Water & Irrigation Districts Registry (Cameron County)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/tceq-water-irrigation-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Commission on Environmental Quality (TCEQ) Water & Irrigation Districts registry filtered to Cameron County (including Cameron County Irrigation Districts #2, #6, #11, #16, Bayview, Brownsville ID, Harlingen ID, and county drainage districts).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/tceq-water-irrigation-districts/tceq-water-irrigation-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `district_number` | `VARCHAR` | 0.0% | Source attribute `district_number` (VARCHAR; publisher has not released a separate field definition). |
| `district_name` | `VARCHAR` | 0.0% | Official TCEQ water or irrigation district name (normalized from upstream `distict_name`). |
| `district_type` | `VARCHAR` | 0.0% | Source attribute `district_type` (VARCHAR; publisher has not released a separate field definition). |
| `activity_status` | `VARCHAR` | 0.0% | Source attribute `activity_status` (VARCHAR; publisher has not released a separate field definition). |
| `district_address_1` | `VARCHAR` | 14.71% | District office street address line 1 (normalized from upstream `distict_address_1`). |
| `bldg_suite` | `VARCHAR` | 79.41% | Source attribute `bldg_suite` (VARCHAR; publisher has not released a separate field definition). |
| `district_address_2` | `VARCHAR` | 82.35% | Source attribute `district_address_2` (VARCHAR; publisher has not released a separate field definition). |
| `district_city` | `VARCHAR` | 14.71% | Source attribute `district_city` (VARCHAR; publisher has not released a separate field definition). |
| `district_state` | `VARCHAR` | 14.71% | Source attribute `district_state` (VARCHAR; publisher has not released a separate field definition). |
| `district_zip_code` | `VARCHAR` | 14.71% | Source attribute `district_zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `district_zip_4` | `VARCHAR` | 20.59% | Source attribute `district_zip_4` (VARCHAR; publisher has not released a separate field definition). |

## Known Upstream Notes

- Individual contact fields (`first_name`, `last_name`, `job_title`, `affiliation`, personal/agent mailing address fields) and mailing-address `longitude`/`latitude` coordinates (7 rows geocoded to Houston law-firm mailing addresses rather than Cameron County district locations) were stripped for privacy and spatial accuracy.
- Upstream TCEQ column-name typos `distict_name` and `distict_address_1` were normalized to `district_name` and `district_address_1`.
- Published as a non-spatial tabular registry (34 Cameron County water, irrigation, drainage, navigation, and municipal utility districts).

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/dataset/Water-Districts/hr84-s96f](https://data.texas.gov/dataset/Water-Districts/hr84-s96f)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** 34
- **Privacy redactions:** Stripped upstream PII fields: `phone`.
- **Mirror sync timestamp:** See `updated` in `collection.json`.
