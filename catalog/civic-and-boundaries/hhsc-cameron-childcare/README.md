# TX HHSC Licensed Childcare & Residential Care Operations (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/hhsc-cameron-childcare/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Health and Human Services Commission (HHSC) licensed child care centers, after-school programs, and care operations in Cameron County, Texas, with licensed capacity, ages served, programs, and inspection/deficiency counts. Operator personal names, emails, phone numbers, and residential home addresses are redacted.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hhsc-cameron-childcare/hhsc-cameron-childcare.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `operation_id` | `VARCHAR` | 0.0% | Source attribute `operation_id` (VARCHAR; publisher has not released a separate field definition). |
| `operation_type` | `VARCHAR` | 0.0% | Source attribute `operation_type` (VARCHAR; publisher has not released a separate field definition). |
| `operation_number` | `VARCHAR` | 0.0% | Source attribute `operation_number` (VARCHAR; publisher has not released a separate field definition). |
| `operation_name` | `VARCHAR` | 0.0% | Source attribute `operation_name` (VARCHAR; publisher has not released a separate field definition). |
| `programs_provided` | `VARCHAR` | 0.5% | Source attribute `programs_provided` (VARCHAR; publisher has not released a separate field definition). |
| `location_address` | `VARCHAR` | 0.0% | Source attribute `location_address` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `type_of_issuance` | `VARCHAR` | 0.0% | Source attribute `type_of_issuance` (VARCHAR; publisher has not released a separate field definition). |
| `issuance_date` | `DATE` | 0.0% | Permit issuance date parsed from TX HHSC ISO timestamp (source field `issuance_date`). |
| `conditions_on_permit` | `VARCHAR` | 0.0% | Source attribute `conditions_on_permit` (VARCHAR; publisher has not released a separate field definition). |
| `accepts_child_care_subsidies` | `VARCHAR` | 0.0% | Source attribute `accepts_child_care_subsidies` (VARCHAR; publisher has not released a separate field definition). |
| `hours_of_operation` | `VARCHAR` | 0.0% | Source attribute `hours_of_operation` (VARCHAR; publisher has not released a separate field definition). |
| `days_of_operation` | `VARCHAR` | 0.0% | Source attribute `days_of_operation` (VARCHAR; publisher has not released a separate field definition). |
| `total_capacity` | `BIGINT` | 0.0% | Source attribute `total_capacity` (VARCHAR; publisher has not released a separate field definition). |
| `open_foster_homes` | `BIGINT` | 0.0% | Source attribute `open_foster_homes` (VARCHAR; publisher has not released a separate field definition). |
| `open_branch_offices` | `BIGINT` | 0.0% | Source attribute `open_branch_offices` (VARCHAR; publisher has not released a separate field definition). |
| `licensed_to_serve_ages` | `VARCHAR` | 1.0% | Source attribute `licensed_to_serve_ages` (VARCHAR; publisher has not released a separate field definition). |
| `corrective_action` | `VARCHAR` | 0.0% | Source attribute `corrective_action` (VARCHAR; publisher has not released a separate field definition). |
| `adverse_action` | `VARCHAR` | 0.0% | Source attribute `adverse_action` (VARCHAR; publisher has not released a separate field definition). |
| `temporarily_closed` | `VARCHAR` | 0.0% | Source attribute `temporarily_closed` (VARCHAR; publisher has not released a separate field definition). |
| `deficiency_high` | `BIGINT` | 0.0% | Source attribute `deficiency_high` (VARCHAR; publisher has not released a separate field definition). |
| `deficiency_medium_high` | `BIGINT` | 0.0% | Source attribute `deficiency_medium_high` (VARCHAR; publisher has not released a separate field definition). |
| `deficiency_medium` | `BIGINT` | 0.0% | Source attribute `deficiency_medium` (VARCHAR; publisher has not released a separate field definition). |
| `deficiency_medium_low` | `BIGINT` | 0.0% | Source attribute `deficiency_medium_low` (VARCHAR; publisher has not released a separate field definition). |
| `deficiency_low` | `BIGINT` | 0.0% | Source attribute `deficiency_low` (VARCHAR; publisher has not released a separate field definition). |
| `total_inspections` | `BIGINT` | 0.0% | Source attribute `total_inspections` (VARCHAR; publisher has not released a separate field definition). |
| `total_assessments` | `BIGINT` | 0.0% | Source attribute `total_assessments` (VARCHAR; publisher has not released a separate field definition). |
| `total_reports` | `BIGINT` | 0.0% | Source attribute `total_reports` (VARCHAR; publisher has not released a separate field definition). |
| `total_self_reports` | `BIGINT` | 0.0% | Source attribute `total_self_reports` (VARCHAR; publisher has not released a separate field definition). |
| `location_address_geo` | `VARCHAR` | 7.46% | Source attribute `location_address_geo` (VARCHAR; publisher has not released a separate field definition). |
| `care_type` | `VARCHAR` | 7.46% | Source attribute `care_type` (VARCHAR; publisher has not released a separate field definition). |
| `operation_status` | `VARCHAR` | 0.0% | Source attribute `operation_status` (VARCHAR; publisher has not released a separate field definition). |
| `address_line` | `VARCHAR` | 7.46% | Source attribute `address_line` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `zipcode` | `VARCHAR` | 0.0% | 5-digit USPS ZIP code normalized from upstream ZIP+4 strings (source field `zipcode`). |
| `website_address` | `VARCHAR` | 73.63% | Source attribute `website_address` (VARCHAR; publisher has not released a separate field definition). |
| `zip4` | `VARCHAR` | 16.42% | 4-digit ZIP+4 suffix for commercial Licensed Centers only (NULL for all residential home-based operations). |

## Known Upstream Notes

- Privacy redaction: all 15 residential home-based childcare rows (`Licensed Child-Care Home`, `Registered Child-Care Home`, `Listed Family Home`) have street addresses (`location_address`, `address_line`, `location_address_geo`), ZIP+4 suffixes (`zip4`), and personal homeowner names in `operation_name` redacted to generic operation-type labels; only city and 5-digit ZIP are retained.
- Numeric capacity, inspection, and deficiency count columns are cast from upstream Socrata strings to 64-bit integers (`BIGINT`), and space-separated ZIP+4 codes are normalized to 5-digit `zipcode` + `zip4`.

## License & Provenance

- **Producer:** Texas Health and Human Services Commission (HHSC)
- **Upstream source:** [https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy](https://data.texas.gov/dataset/HHSC-CCL-Daycare-and-Residential-Operations-Data/bc5r-88dy)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
