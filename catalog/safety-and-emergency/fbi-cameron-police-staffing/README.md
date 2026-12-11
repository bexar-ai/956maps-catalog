# FBI Police Employee Staffing (LEOKA/LEE) — Cameron County Agencies (1960–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-cameron-police-staffing/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Longitudinal annual police staffing series (1960–2025) from the FBI Crime Data Explorer Law Enforcement Employees (`lee_1960_2025.csv`) extract covering 31 Cameron County law enforcement ORIs (including Brownsville PD, Harlingen PD, San Benito PD, Cameron County Sheriff's Office, South Padre Island PD, Port Isabel PD, Los Fresnos PD, La Feria PD, Laguna Vista PD, Rio Hondo PD, Palm Valley PD, Rancho Viejo PD, Primera PD, Combes PD, Indian Lake PD, Port of Brownsville PD, TSTC Harlingen PD, and UTRGV PD). Provides sworn officer and civilian headcounts by sex along with normalized staffing rates per 1,000 residents.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, population, officer_ct, civilian_ct, officers_per_1k
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-police-staffing/fbi-cameron-police-staffing.parquet')
WHERE year >= 2020
ORDER BY year DESC, officer_ct DESC
LIMIT 20;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI Originating Agency Identifier (ORI). |
| `agency_name` | `VARCHAR` | 0.0% | Canonical FBI law enforcement agency name. |
| `agency_type` | `VARCHAR` | 0.0% | FBI agency classification (`City`, `County`, `University or College`, `Other`). |
| `municipality` | `VARCHAR` | 0.0% | Normalized Cameron County municipality or institutional label. |
| `counties` | `VARCHAR` | 0.0% | County or multi-county jurisdiction (`CAMERON` or `CAMERON, HIDALGO` for UTRGV PD). |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `straddles_county_line` | `BOOLEAN` | 0.0% | True for UTRGV PD (`TX1084100`), headquartered in Hidalgo County while patrolling Cameron County campuses. |
| `year` | `INTEGER` | 0.0% | Reporting calendar year. |
| `data_year` | `INTEGER` | 0.0% | Original FBI LEE reporting calendar year. |
| `population_group_desc` | `VARCHAR` | 0.0% | FBI population group tier description. |
| `population` | `INTEGER` | 0.0% | Service population reported by FBI UCR for the agency-year (0 for non-municipal/university agencies). |
| `male_officer_ct` | `INTEGER` | 0.0% | Count of full-time male sworn law enforcement officers. |
| `male_civilian_ct` | `INTEGER` | 0.0% | Count of full-time male civilian employees. |
| `male_total_ct` | `INTEGER` | 0.0% | Total male full-time law enforcement employees. |
| `female_officer_ct` | `INTEGER` | 0.0% | Count of full-time female sworn law enforcement officers. |
| `female_civilian_ct` | `INTEGER` | 0.0% | Count of full-time female civilian employees. |
| `female_total_ct` | `INTEGER` | 0.0% | Total female full-time law enforcement employees. |
| `officer_ct` | `INTEGER` | 0.0% | Total full-time sworn law enforcement officers. |
| `civilian_ct` | `INTEGER` | 0.0% | Total full-time civilian law enforcement employees. |
| `total_employees_ct` | `INTEGER` | 0.0% | Total full-time police employees (sworn + civilian). |
| `officers_per_1k` | `DOUBLE` | 16.14% | Sworn officers per 1,000 residents (null where population is 0). |
| `total_employees_per_1k` | `DOUBLE` | 16.14% | Total employees per 1,000 residents (null where population is 0). |

## Known Biases, Caveats & Data Preparation

- Annual staffing snapshots reflect October 31 full-time employee counts reported voluntarily by agencies to FBI UCR.
- Non-municipal agencies (university, ISD, port, constable, and park ranger departments) report `population = 0`; `officers_per_1k` is null for those rows.
- UTRGV PD (`TX1084100`, `straddles_county_line = true`) serves campuses in both Cameron County (Brownsville, Harlingen Medical, Port Isabel) and Hidalgo County (Edinburg).
- Agencies that did not submit LEE staffing surveys in a given year (including non-NIBRS agencies such as Santa Rosa PD and Los Indios PD in recent years) have no row for that year; consult `tcole-cameron-traffic-stops` for complete 40-agency operational coverage.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
