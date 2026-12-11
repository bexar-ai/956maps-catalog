# Texas DPS 'Crime in Texas' Annual Crime by Agency — Cameron County (2019–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-dps-cameron-crime-by-agency/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Multi-year agency-level annual crime statistics (2019–2025) parsed directly from official Texas DPS 'Crime in Texas' Crimes by Jurisdiction Excel workbooks (`CAMERON` county tab plus UTRGV PD `TX1084100` from the `HIDALGO` tab, enriched with each year's statewide `Family Violence`, `Sexual Assault`, and `Hate Crime` tabs). Covers 29 reporting agencies in 2025 (28 Cameron County agencies + UTRGV PD) and powers the spatial choropleth `cameron-municipal-crime-rates-2025`.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, population, offenses, rate_per_100k, clearance_pct, violent_offenses, property_offenses
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-crime-by-agency/tx-dps-cameron-crime-by-agency.parquet')
WHERE year = 2025 AND population > 0
ORDER BY rate_per_100k DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `year` | `BIGINT` | 0.0% | Reporting calendar year (2019–2025). |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI/DPS Originating Agency Identifier (ORI). |
| `agency_name` | `VARCHAR` | 0.0% | Standardized agency name. |
| `agency_name_raw` | `VARCHAR` | 0.0% | Exact agency label as published in the Texas DPS workbook. |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `reporting_county` | `VARCHAR` | 0.0% | Texas DPS county worksheet (`Cameron`, or `Hidalgo` for straddling UTRGV PD `TX1084100`). |
| `population` | `BIGINT` | 0.0% | Texas DPS agency service population estimate (0 for non-municipal/ISD/university/constable agencies). |
| `offenses` | `BIGINT` | 0.0% | Total annual Index Crime offenses reported. |
| `rate_per_100k` | `DOUBLE` | 34.18% | Index Crime rate per 100,000 residents (null where population is 0). |
| `clearances` | `BIGINT` | 0.0% | Total Index Crime offenses cleared by arrest or exceptional means. |
| `clearance_pct` | `DOUBLE` | 0.0% | Index Crime clearance percentage (`clearances / offenses * 100`). |
| `arrests` | `BIGINT` | 0.0% | Total Index Crime arrests reported. |
| `months_reported` | `DOUBLE` | 0.63% | Number of months submitted to Texas DPS in the reporting year. |
| `violent_offenses` | `BIGINT` | 0.0% | Violent Index offenses (`murder + rape + robbery + aggravated_assault`). |
| `property_offenses` | `BIGINT` | 0.0% | Property Index offenses (`burglary + larceny + auto_theft`). |
| `murder` | `BIGINT` | 0.0% | Reported murder and non-negligent manslaughter offenses. |
| `rape` | `BIGINT` | 0.0% | Reported rape offenses. |
| `robbery` | `BIGINT` | 0.0% | Reported robbery offenses. |
| `aggravated_assault` | `BIGINT` | 0.0% | Reported aggravated assault offenses. |
| `burglary` | `BIGINT` | 0.0% | Reported burglary offenses. |
| `larceny` | `BIGINT` | 0.0% | Reported larceny-theft offenses. |
| `auto_theft` | `BIGINT` | 0.0% | Reported motor vehicle theft offenses. |
| `arson` | `DOUBLE` | 50.63% | Reported arson offenses. |
| `human_trafficking` | `DOUBLE` | 50.63% | Reported human trafficking offenses. |
| `family_violence_incidents` | `DOUBLE` | 62.66% | Supplemental family violence incident count from the DPS Family Violence tab. |
| `sexual_assault_incidents` | `DOUBLE` | 70.25% | Supplemental sexual assault incident count from the DPS Sexual Assault tab. |
| `hate_crime_incidents` | `DOUBLE` | 93.67% | Supplemental hate crime incident count from the DPS Hate Crime tab. |

## Known Biases, Caveats & Data Preparation

- Santa Rosa PD (`TX0311000`) and Los Indios PD (`TX0313800`) did not submit 2025 DPS UCR/NIBRS reports (their operational traffic stop counts are available in `tcole-cameron-traffic-stops`).
- UTRGV PD (`TX1084100`) appears on the Texas DPS `HIDALGO` sheet (`reporting_county = 'Hidalgo'`) because its headquarters is in Edinburg, while patrolling UTRGV campuses in Brownsville, Harlingen, and Port Isabel.
- Non-municipal agencies (ISD PDs, Constables, Park Rangers, Port of Brownsville PD, TSTC Harlingen PD, UTRGV PD) report `population = 0`; `rate_per_100k` is null for those agencies.

## Official References & Provenance

- **Producer:** [Texas Department of Public Safety (Crime Records Division)](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/crime-texas](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **License:** `other` ([Texas Public Government Statistical Data (Texas DPS)](https://www.dps.texas.gov/section/crime-records/crime-texas))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
