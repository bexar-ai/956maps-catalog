# Texas DPS Border & Peer County Crime Summary (Cameron County Benchmark)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-dps-border-crime-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

County-level Texas DPS summary table (`data.texas.gov/resource/2pv3-q62s`) benchmarking Cameron County (`is_cameron = true`, 859 reported incidents in 2021) alongside neighboring Hidalgo County (2,029), El Paso County (1,650), Webb County, and peer Texas counties. Retains all 21 counties from the upstream dataset so Cameron County can be analyzed in cross-border regional context.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT year, county, is_cameron, totals_by_county
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-border-crime-cameron/tx-dps-border-crime-cameron.parquet')
ORDER BY totals_by_county DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `year` | `BIGINT` | 0.0% | Reporting calendar year (`2021`). |
| `county` | `VARCHAR` | 0.0% | Texas county name (`Cameron` plus 20 peer Texas border/metro counties). |
| `is_cameron` | `BOOLEAN` | 0.0% | Boolean flag highlighting Cameron County (`true` for Cameron, `false` for peer benchmark counties). |
| `totals_by_county` | `BIGINT` | 0.0% | Reported county crime summary total published by Texas DPS. |

## Known Biases, Caveats & Data Preparation

- Upstream Socrata dataset `2pv3-q62s` currently contains 21 county rows for reporting year 2021 only.
- For full multi-year (2019–2025) agency-level crime rates in Cameron County, use `tx-dps-cameron-crime-by-agency` and `fbi-nibrs-cameron-incidents`.

## Official References & Provenance

- **Producer:** [Texas Department of Public Safety (via data.texas.gov)](https://data.texas.gov/)
- **Authoritative source page:** [https://data.texas.gov/dataset/2pv3-q62s](https://data.texas.gov/dataset/2pv3-q62s)
- **License:** `other` ([Texas Public Information (data.texas.gov)](https://data.texas.gov/))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
