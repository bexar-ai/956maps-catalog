# Texas DPS Computerized Criminal History (CCH) Arrests & Convictions by Statute — Cameron County (2023–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-dps-cameron-cch-statutes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Three-year (2023–2025) Cameron County criminal history tallies from the Texas DPS 2026 Computerized Criminal History (CCH) release (`aareststatscnty26.xlsx` and `convstatscnty26.xlsx`), covering 642 distinct arrest statute lines and 339 conviction statute lines split by Adult vs. Juvenile counts. Enables statute-level analysis of DWI, controlled substance possession, assault, family violence, and weapons charges across Cameron County.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT record_type, statute, citation, offense_description, total_2023, total_2024, total_2025, total_3yr
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-cch-statutes/tx-dps-cameron-cch-statutes.parquet')
WHERE record_type = 'arrest'
ORDER BY total_3yr DESC
LIMIT 20;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `record_type` | `VARCHAR` | 0.0% | Record category (`arrest` or `conviction`). |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `year` | `BIGINT` | 0.0% | Latest full calendar year included in the 3-year CCH window (`2025`, published Jan 2026). |
| `statute` | `VARCHAR` | 0.0% | Texas code abbreviation (e.g., `PC` Penal Code, `HSC` Health & Safety Code, `TRC` Transportation Code, `ABC` Alcoholic Beverage Code). |
| `citation` | `VARCHAR` | 0.0% | Exact statutory section citation (e.g., `49.04`, `22.01(a)(1)`). |
| `offense_code` | `VARCHAR` | 0.0% | 8-digit Texas DPS Computerized Criminal History offense code. |
| `offense_description` | `VARCHAR` | 0.0% | Statutory offense title from Texas DPS CCH. |
| `adult_2023` | `BIGINT` | 0.0% | 2023 adult arrest or conviction count. |
| `juvenile_2023` | `BIGINT` | 0.0% | 2023 juvenile arrest or conviction count. |
| `total_2023` | `BIGINT` | 0.0% | 2023 combined adult + juvenile count. |
| `adult_2024` | `BIGINT` | 0.0% | 2024 adult arrest or conviction count. |
| `juvenile_2024` | `BIGINT` | 0.0% | 2024 juvenile arrest or conviction count. |
| `total_2024` | `BIGINT` | 0.0% | 2024 combined adult + juvenile count. |
| `adult_2025` | `BIGINT` | 0.0% | 2025 adult arrest or conviction count. |
| `juvenile_2025` | `BIGINT` | 0.0% | 2025 juvenile arrest or conviction count. |
| `total_2025` | `BIGINT` | 0.0% | 2025 combined adult + juvenile count. |
| `total_3yr` | `BIGINT` | 0.0% | Cumulative 2023–2025 total count across adults and juveniles. |

## Known Biases, Caveats & Data Preparation

- Counts reflect fingerprint-supported Class B misdemeanor and higher offenses reported to the Texas DPS CCH repository; Class C citation-only offenses are excluded.
- Conviction counts lag arrest counts due to court disposition timelines.
- Aggregate countywide statistics only; zero personally identifiable information.

## Official References & Provenance

- **Producer:** [Texas Department of Public Safety (Crime Records Division)](https://www.dps.texas.gov/section/crime-records/criminal-history-statistics)
- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/criminal-history-statistics](https://www.dps.texas.gov/section/crime-records/criminal-history-statistics)
- **License:** `other` ([Texas Public Government Statistical Data (Texas DPS)](https://www.dps.texas.gov/section/crime-records/criminal-history-statistics))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
