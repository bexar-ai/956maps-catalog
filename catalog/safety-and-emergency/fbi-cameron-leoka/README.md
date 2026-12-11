# FBI Law Enforcement Officers Killed and Assaulted (LEOKA) — Cameron County (1995–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-cameron-leoka/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Annual records of assaults on sworn law enforcement officers (1995–2025) reported by 20 Cameron County and UTRGV law enforcement agencies to the FBI LEOKA (Law Enforcement Officers Killed and Assaulted) program. Breaks down assaults by officer activity, patrol assignment type, weapon used against officers, and clearance count.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, sum(total_assaults_by_weapon) AS assaults, sum(weapon_firearm) AS firearm_assaults
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-leoka/fbi-cameron-leoka.parquet')
WHERE year >= 2020
GROUP BY 1, 2
ORDER BY year DESC, assaults DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI Originating Agency Identifier (ORI). |
| `agency_name` | `VARCHAR` | 0.0% | Canonical FBI agency name. |
| `agency_type` | `VARCHAR` | 0.0% | FBI agency classification. |
| `municipality` | `VARCHAR` | 0.0% | Normalized Cameron County municipality or institutional label. |
| `counties` | `VARCHAR` | 0.0% | County or multi-county jurisdiction. |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `straddles_county_line` | `BOOLEAN` | 0.0% | True for UTRGV PD (`TX1084100`). |
| `year` | `INTEGER` | 0.0% | Reporting calendar year. |
| `data_year` | `INTEGER` | 0.0% | Original FBI LEOKA reporting year. |
| `population_group_desc` | `VARCHAR` | 0.0% | FBI population group tier description. |
| `activity_code` | `VARCHAR` | 0.0% | FBI LEOKA activity code (01–11). |
| `activity_name` | `VARCHAR` | 0.0% | Decoded officer activity category at time of assault. |
| `two_officer_vehicle` | `INTEGER` | 0.0% | Assaults involving a two-officer patrol vehicle. |
| `one_officer_alone` | `INTEGER` | 0.0% | Assaults involving a one-officer vehicle acting alone. |
| `one_officer_assisted` | `INTEGER` | 0.0% | Assaults involving a one-officer vehicle with assistance. |
| `det_spe_alone` | `INTEGER` | 0.0% | Assaults involving a detective or special assignment officer alone. |
| `det_spe_assisted` | `INTEGER` | 0.0% | Assaults involving a detective or special assignment officer assisted. |
| `other_alone` | `INTEGER` | 0.0% | Assaults involving other assignment alone. |
| `other_assisted` | `INTEGER` | 0.0% | Assaults involving other assignment assisted. |
| `total_assaults_by_assignment` | `INTEGER` | 0.0% | Total officer assaults summed across assignment categories. |
| `weapon_firearm` | `INTEGER` | 0.0% | Assaults with a firearm. |
| `weapon_knife` | `INTEGER` | 0.0% | Assaults with a knife or cutting instrument. |
| `weapon_hands_fists_feet` | `INTEGER` | 0.0% | Assaults with hands, fists, or feet. |
| `weapon_other` | `INTEGER` | 0.0% | Assaults with other dangerous weapons. |
| `total_assaults_by_weapon` | `INTEGER` | 0.0% | Total officer assaults summed across weapon categories. |
| `cleared_count` | `INTEGER` | 0.0% | Number of officer assault incidents cleared. |

## Known Biases, Caveats & Data Preparation

- Reflects agency-reported LEOKA officer assault tallies; zero-assault activity rows are omitted to keep the table compact.
- Contains zero personally identifiable information.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
