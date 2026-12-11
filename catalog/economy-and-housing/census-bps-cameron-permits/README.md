# US Census Building Permits Survey (BPS) — Cameron County Residential Housing Starts (2015–2026)

**[Open in data browser](https://956maps.com/#/economy-and-housing/census-bps-cameron-permits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Multi-year US Census Bureau Building Permits Survey (2015–2025 annual totals plus 2026 YTD) for Cameron County, Texas (FIPS 48061), breaking out 1-unit, 2-unit, 3–4-unit, and 5+-unit residential permits, building counts, and reported construction valuations.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-bps-cameron-permits/census-bps-cameron-permits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `survey_year` | `BIGINT` | 0.0% | Source attribute `survey_year` (BIGINT; publisher has not released a separate field definition). |
| `period_type` | `VARCHAR` | 0.0% | Source attribute `period_type` (VARCHAR; publisher has not released a separate field definition). |
| `survey_date` | `VARCHAR` | 0.0% | Source attribute `survey_date` (VARCHAR; publisher has not released a separate field definition). |
| `state_fips` | `VARCHAR` | 0.0% | Source attribute `state_fips` (VARCHAR; publisher has not released a separate field definition). |
| `county_fips` | `VARCHAR` | 0.0% | Source attribute `county_fips` (VARCHAR; publisher has not released a separate field definition). |
| `geoid` | `VARCHAR` | 0.0% | Source attribute `geoid` (VARCHAR; publisher has not released a separate field definition). |
| `county_name` | `VARCHAR` | 0.0% | Source attribute `county_name` (VARCHAR; publisher has not released a separate field definition). |
| `units_1_bldgs` | `BIGINT` | 0.0% | Source attribute `units_1_bldgs` (BIGINT; publisher has not released a separate field definition). |
| `units_1_units` | `BIGINT` | 0.0% | Source attribute `units_1_units` (BIGINT; publisher has not released a separate field definition). |
| `units_1_value_usd` | `BIGINT` | 0.0% | Source attribute `units_1_value_usd` (BIGINT; publisher has not released a separate field definition). |
| `units_2_bldgs` | `BIGINT` | 0.0% | Source attribute `units_2_bldgs` (BIGINT; publisher has not released a separate field definition). |
| `units_2_units` | `BIGINT` | 0.0% | Source attribute `units_2_units` (BIGINT; publisher has not released a separate field definition). |
| `units_2_value_usd` | `BIGINT` | 0.0% | Source attribute `units_2_value_usd` (BIGINT; publisher has not released a separate field definition). |
| `units_3_4_bldgs` | `BIGINT` | 0.0% | Source attribute `units_3_4_bldgs` (BIGINT; publisher has not released a separate field definition). |
| `units_3_4_units` | `BIGINT` | 0.0% | Source attribute `units_3_4_units` (BIGINT; publisher has not released a separate field definition). |
| `units_3_4_value_usd` | `BIGINT` | 0.0% | Source attribute `units_3_4_value_usd` (BIGINT; publisher has not released a separate field definition). |
| `units_5plus_bldgs` | `BIGINT` | 0.0% | Source attribute `units_5plus_bldgs` (BIGINT; publisher has not released a separate field definition). |
| `units_5plus_units` | `BIGINT` | 0.0% | Source attribute `units_5plus_units` (BIGINT; publisher has not released a separate field definition). |
| `units_5plus_value_usd` | `BIGINT` | 0.0% | Source attribute `units_5plus_value_usd` (BIGINT; publisher has not released a separate field definition). |
| `total_units` | `BIGINT` | 0.0% | Source attribute `total_units` (BIGINT; publisher has not released a separate field definition). |
| `total_value_usd` | `BIGINT` | 0.0% | Source attribute `total_value_usd` (BIGINT; publisher has not released a separate field definition). |
| `survey_month` | `BIGINT` | 91.67% | Month (1–12) for monthly/YTD rows (`NULL` for full-year annual totals). |

## Known Upstream Notes

- `survey_date` retains Census BPS native period codes mixing 4-digit annual (`YYYY`) and 6-digit year-to-date/monthly (`YYYYMM`) strings; use `period_type`, `survey_year`, and `survey_month` for typed filtering.

## License & Provenance

- **Producer:** US Census Bureau
- **Upstream source:** [https://www.census.gov/construction/bps/](https://www.census.gov/construction/bps/)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
