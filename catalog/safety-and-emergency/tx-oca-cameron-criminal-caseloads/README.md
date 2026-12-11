# Texas OCA District & County Criminal Court Caseloads — Cameron County (2018–2026)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-oca-cameron-criminal-caseloads/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Criminal court docket performance for Cameron County District Courts (felonies) and County Courts (misdemeanors) from the Texas Office of Court Administration via data.texas.gov (`bxc4-y9ux` annual 2018–2022 + `hp5g-u8vi` monthly 2023–2026; 96 total rows). Tracks beginning pending dockets, cases added, cases disposed, ending pending backlog, clearance rates (`cases_disposed / cases_added * 100`), and net backlog change.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT court, year,
       sum(cases_added) AS added,
       sum(cases_disposed) AS disposed,
       round(sum(cases_disposed) * 100.0 / nullif(sum(cases_added), 0), 1) AS clearance_pct
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oca-cameron-criminal-caseloads/tx-oca-cameron-criminal-caseloads.parquet')
GROUP BY 1, 2
ORDER BY court, year;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `period_granularity` | `VARCHAR` | 0.0% | Reporting cadence (`annual` for 2018–2022, `monthly` for 2023–2026). |
| `court` | `VARCHAR` | 0.0% | Court tier (`District` for felony courts, `County` for misdemeanor courts). |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `year` | `BIGINT` | 0.0% | Calendar year. |
| `month` | `DOUBLE` | 10.42% | Calendar month (1–12 for monthly rows; null for annual rows). |
| `period_start_date` | `VARCHAR` | 0.0% | Start date of reporting period (`YYYY-MM-DD`). |
| `population` | `BIGINT` | 0.0% | Cameron County population figure reported by Texas OCA. |
| `pending_beginning` | `DOUBLE` | 2.08% | Active pending criminal cases at period start. |
| `cases_added` | `DOUBLE` | 2.08% | New criminal cases filed or added during period. |
| `cases_disposed` | `DOUBLE` | 2.08% | Criminal cases disposed during period. |
| `pending_end` | `DOUBLE` | 2.08% | Active pending criminal cases at period end. |
| `clearance_rate_pct` | `DOUBLE` | 2.08% | Court clearance rate (`cases_disposed / cases_added * 100`). |
| `net_backlog_change` | `DOUBLE` | 2.08% | Net change in pending docket (`pending_end - pending_beginning`). |

## Known Biases, Caveats & Data Preparation

- Combines annual historical series (`period_granularity = 'annual'`, 2018–2022) and monthly series (`period_granularity = 'monthly'`, 2023–2026) without overlapping years.
- Aggregate court docket metrics only; zero defendant or party PII.

## Official References & Provenance

- **Producer:** [Texas Office of Court Administration (via data.texas.gov)](https://www.txcourts.gov/oca/)
- **Authoritative source page:** [https://data.texas.gov/dataset/hp5g-u8vi](https://data.texas.gov/dataset/hp5g-u8vi)
- **License:** `other` ([Texas Public Information (data.texas.gov)](https://data.texas.gov/))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
