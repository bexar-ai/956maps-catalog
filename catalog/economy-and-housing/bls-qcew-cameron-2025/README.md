# BLS Quarterly Census of Employment & Wages (QCEW) — Cameron County (2025 Annual)

**[Open in data browser](https://956maps.com/#/economy-and-housing/bls-qcew-cameron-2025/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Bureau of Labor Statistics (BLS) 2025 annual Quarterly Census of Employment and Wages (QCEW) for Cameron County, Texas (FIPS 48061), providing NAICS industry establishment counts, annual average employment, total wages, average weekly/annual pay, and location quotients.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/bls-qcew-cameron-2025/bls-qcew-cameron-2025.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `area_fips` | `VARCHAR` | 0.0% | Source attribute `area_fips` (VARCHAR; publisher has not released a separate field definition). |
| `own_code` | `VARCHAR` | 0.0% | Source attribute `own_code` (VARCHAR; publisher has not released a separate field definition). |
| `industry_code` | `VARCHAR` | 0.0% | Source attribute `industry_code` (VARCHAR; publisher has not released a separate field definition). |
| `agglvl_code` | `VARCHAR` | 0.0% | Source attribute `agglvl_code` (VARCHAR; publisher has not released a separate field definition). |
| `size_code` | `VARCHAR` | 0.0% | Source attribute `size_code` (VARCHAR; publisher has not released a separate field definition). |
| `year` | `BIGINT` | 0.0% | Source attribute `year` (BIGINT; publisher has not released a separate field definition). |
| `qtr` | `VARCHAR` | 0.0% | Source attribute `qtr` (VARCHAR; publisher has not released a separate field definition). |
| `disclosure_code` | `VARCHAR` | 43.82% | Source attribute `disclosure_code` (VARCHAR; publisher has not released a separate field definition). |
| `annual_avg_estabs` | `BIGINT` | 0.0% | Source attribute `annual_avg_estabs` (BIGINT; publisher has not released a separate field definition). |
| `annual_avg_emplvl` | `BIGINT` | 0.0% | Source attribute `annual_avg_emplvl` (BIGINT; publisher has not released a separate field definition). |
| `total_annual_wages` | `BIGINT` | 0.0% | Source attribute `total_annual_wages` (BIGINT; publisher has not released a separate field definition). |
| `taxable_annual_wages` | `BIGINT` | 0.0% | Source attribute `taxable_annual_wages` (BIGINT; publisher has not released a separate field definition). |
| `annual_contributions` | `BIGINT` | 0.0% | Source attribute `annual_contributions` (BIGINT; publisher has not released a separate field definition). |
| `annual_avg_wkly_wage` | `BIGINT` | 0.0% | Source attribute `annual_avg_wkly_wage` (BIGINT; publisher has not released a separate field definition). |
| `avg_annual_pay` | `BIGINT` | 0.0% | Source attribute `avg_annual_pay` (BIGINT; publisher has not released a separate field definition). |
| `lq_disclosure_code` | `VARCHAR` | 43.82% | Source attribute `lq_disclosure_code` (VARCHAR; publisher has not released a separate field definition). |
| `lq_annual_avg_estabs` | `DOUBLE` | 0.0% | Source attribute `lq_annual_avg_estabs` (DOUBLE; publisher has not released a separate field definition). |
| `lq_annual_avg_emplvl` | `DOUBLE` | 0.0% | Source attribute `lq_annual_avg_emplvl` (DOUBLE; publisher has not released a separate field definition). |
| `lq_total_annual_wages` | `DOUBLE` | 0.0% | Source attribute `lq_total_annual_wages` (DOUBLE; publisher has not released a separate field definition). |
| `lq_taxable_annual_wages` | `DOUBLE` | 0.0% | Source attribute `lq_taxable_annual_wages` (DOUBLE; publisher has not released a separate field definition). |
| `lq_annual_contributions` | `DOUBLE` | 0.0% | Source attribute `lq_annual_contributions` (DOUBLE; publisher has not released a separate field definition). |
| `lq_annual_avg_wkly_wage` | `DOUBLE` | 0.0% | Source attribute `lq_annual_avg_wkly_wage` (DOUBLE; publisher has not released a separate field definition). |
| `lq_avg_annual_pay` | `DOUBLE` | 0.0% | Source attribute `lq_avg_annual_pay` (DOUBLE; publisher has not released a separate field definition). |
| `oty_disclosure_code` | `VARCHAR` | 41.72% | Source attribute `oty_disclosure_code` (VARCHAR; publisher has not released a separate field definition). |
| `oty_annual_avg_estabs_chg` | `BIGINT` | 0.0% | Source attribute `oty_annual_avg_estabs_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_annual_avg_estabs_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_annual_avg_estabs_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_annual_avg_emplvl_chg` | `BIGINT` | 0.0% | Source attribute `oty_annual_avg_emplvl_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_annual_avg_emplvl_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_annual_avg_emplvl_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_total_annual_wages_chg` | `BIGINT` | 0.0% | Source attribute `oty_total_annual_wages_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_total_annual_wages_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_total_annual_wages_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_taxable_annual_wages_chg` | `BIGINT` | 0.0% | Source attribute `oty_taxable_annual_wages_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_taxable_annual_wages_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_taxable_annual_wages_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_annual_contributions_chg` | `BIGINT` | 0.0% | Source attribute `oty_annual_contributions_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_annual_contributions_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_annual_contributions_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_annual_avg_wkly_wage_chg` | `BIGINT` | 0.0% | Source attribute `oty_annual_avg_wkly_wage_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_annual_avg_wkly_wage_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_annual_avg_wkly_wage_pct_chg` (DOUBLE; publisher has not released a separate field definition). |
| `oty_avg_annual_pay_chg` | `BIGINT` | 0.0% | Source attribute `oty_avg_annual_pay_chg` (BIGINT; publisher has not released a separate field definition). |
| `oty_avg_annual_pay_pct_chg` | `DOUBLE` | 0.0% | Source attribute `oty_avg_annual_pay_pct_chg` (DOUBLE; publisher has not released a separate field definition). |


## Known Upstream Notes

- Mandatory suppression filter: 964 of 1,716 rows (56.2%) have `disclosure_code = 'N'` (BLS confidentiality suppression) where `annual_avg_emplvl` and `annual_avg_wkly_wage` are zero-filled by BLS. Always filter `WHERE disclosure_code IS NULL` before computing averages or wage summaries.
- `industry_code = '999999'` (1 row) is BLS's official NAICS code for Unclassified Establishments, not a missing-value sentinel.

## License & Provenance

- **Producer:** US Bureau of Labor Statistics (BLS)
- **Upstream source:** [https://www.bls.gov/cew/](https://www.bls.gov/cew/)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
