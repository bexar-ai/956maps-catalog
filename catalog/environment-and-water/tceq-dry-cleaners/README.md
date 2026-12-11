# TCEQ Operating & Historical Dry Cleaner Registrations (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-dry-cleaners/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Combined TCEQ Operating (`qfph-9bnd`) and Historical (`xcc6-2a52`) Dry Cleaner Remediation Program registrations in Cameron County (important chlorinated-solvent PCE/TCE environmental screening layer), tagged by `registry_status`. Phone numbers, billing addresses, and account numbers have been stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-dry-cleaners/tceq-dry-cleaners.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `registration_id` | `VARCHAR` | 0.0% | Source attribute `registration_id` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_entity_number_rn` | `VARCHAR` | 0.0% | Source attribute `regulated_entity_number_rn` (VARCHAR; publisher has not released a separate field definition). |
| `regulated_entity_name` | `VARCHAR` | 0.0% | Source attribute `regulated_entity_name` (VARCHAR; publisher has not released a separate field definition). |
| `location_type` | `VARCHAR` | 0.0% | Source attribute `location_type` (VARCHAR; publisher has not released a separate field definition). |
| `expiration_date` | `VARCHAR` | 64.86% | Source attribute `expiration_date` (VARCHAR; publisher has not released a separate field definition). |
| `solvent_fee_status` | `VARCHAR` | 0.0% | Source attribute `solvent_fee_status` (VARCHAR; publisher has not released a separate field definition). |
| `location_address` | `VARCHAR` | 0.0% | Source attribute `location_address` (VARCHAR; publisher has not released a separate field definition). |
| `location_city` | `VARCHAR` | 0.0% | Source attribute `location_city` (VARCHAR; publisher has not released a separate field definition). |
| `location_state` | `VARCHAR` | 0.0% | Source attribute `location_state` (VARCHAR; publisher has not released a separate field definition). |
| `location_zip_code` | `VARCHAR` | 0.0% | Source attribute `location_zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `location_zip_code_extension` | `VARCHAR` | 0.0% | Source attribute `location_zip_code_extension` (VARCHAR; publisher has not released a separate field definition). |
| `location_county` | `VARCHAR` | 0.0% | Source attribute `location_county` (VARCHAR; publisher has not released a separate field definition). |
| `tceq_region_for_location` | `VARCHAR` | 0.0% | Source attribute `tceq_region_for_location` (VARCHAR; publisher has not released a separate field definition). |
| `customer_number_cn` | `VARCHAR` | 0.0% | Source attribute `customer_number_cn` (VARCHAR; publisher has not released a separate field definition). |
| `customer_name` | `VARCHAR` | 0.0% | Source attribute `customer_name` (VARCHAR; publisher has not released a separate field definition). |
| `status_year` | `VARCHAR` | 0.0% | Source attribute `status_year` (VARCHAR; publisher has not released a separate field definition). |
| `fund_eligibility` | `BOOLEAN` | 0.0% | Source attribute `fund_eligibility` (BOOLEAN; publisher has not released a separate field definition). |
| `gross_receipt_amount` | `VARCHAR` | 3.6% | Source attribute `gross_receipt_amount` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_number` | `VARCHAR` | 18.02% | Source attribute `outlet_number` (VARCHAR; publisher has not released a separate field definition). |
| `location_name` | `VARCHAR` | 58.11% | Source attribute `location_name` (VARCHAR; publisher has not released a separate field definition). |
| `solvent_type` | `VARCHAR` | 58.11% | Source attribute `solvent_type` (VARCHAR; publisher has not released a separate field definition). |
| `capacity_gallons` | `VARCHAR` | 58.11% | Source attribute `capacity_gallons` (VARCHAR; publisher has not released a separate field definition). |
| `registry_status` | `VARCHAR` | 0.0% | Source attribute `registry_status` (VARCHAR; publisher has not released a separate field definition). |
| `certificate_status` | `VARCHAR` | 4.5% | Source attribute `certificate_status` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/qfph-9bnd](https://data.texas.gov/resource/qfph-9bnd)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `222`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
