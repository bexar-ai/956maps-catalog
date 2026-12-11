# FBI NIBRS Reported Crime Incidents & Offenses — All Cameron County Agencies (2018–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-nibrs-cameron-incidents/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Incident- and offense-level FBI NIBRS records (2018–2025) extracted from annual Texas statewide FBI Crime Data Explorer archives and filtered to all 31 Cameron-area ORIs (30 `TX031*` agencies plus UTRGV PD `TX1084100`). Across 2018–2025, 28 ORIs reported active NIBRS incident records. Each row represents one Group A criminal offense linked to its parent incident date, hour, location type, decoded weapons, bias motivation, exceptional clearance status, and incident-level offense/victim/arrestee counts. Sorted by `(ori, incident_date, incident_id, offense_id)` with `ROW_GROUP_SIZE=16384` and ZSTD compression for fast single-agency HTTP range-request queries.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, count(*) AS offenses, count(DISTINCT incident_id) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-incidents/fbi-nibrs-cameron-incidents.parquet')
WHERE year >= 2023
GROUP BY 1, 2
ORDER BY year DESC, offenses DESC
LIMIT 25;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI Originating Agency Identifier (ORI); primary Parquet sort key. |
| `agency_name` | `VARCHAR` | 0.0% | Canonical FBI Crime Data Explorer law enforcement agency name. |
| `agency_type` | `VARCHAR` | 0.0% | FBI agency classification (`City`, `County`, `University or College`, or `Other`). |
| `municipality` | `VARCHAR` | 0.0% | Normalized Cameron County municipality, unincorporated county, or district label. |
| `counties` | `VARCHAR` | 0.0% | Texas county coverage (`CAMERON` or `CAMERON, HIDALGO` for UTRGV PD). |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `straddles_county_line` | `BOOLEAN` | 0.0% | True for UTRGV PD (`TX1084100`), which patrols campuses in Cameron and Hidalgo counties. |
| `incident_id` | `BIGINT` | 0.0% | Unique FBI NIBRS incident identifier. |
| `offense_id` | `BIGINT` | 0.0% | Unique FBI NIBRS offense record identifier. |
| `incident_date` | `DATE` | 0.0% | Calendar date the incident occurred or was reported (`YYYY-MM-DD`). |
| `year` | `INTEGER` | 0.0% | Calendar year extracted from `incident_date` (2018–2025). |
| `month` | `INTEGER` | 0.0% | Calendar month (1–12) extracted from `incident_date`. |
| `incident_hour` | `INTEGER` | 2.15% | Hour of day (0–23) the incident occurred, or null when unknown. |
| `offense_code` | `VARCHAR` | 0.0% | Standard 3-character FBI NIBRS Group A offense code. |
| `offense_name` | `VARCHAR` | 0.0% | Decoded FBI NIBRS offense description. |
| `offense_category` | `VARCHAR` | 0.0% | Decoded FBI NIBRS high-level offense category. |
| `crime_against` | `VARCHAR` | 0.0% | NIBRS target classification (`Person`, `Property`, `Society`, or `Not a Crime`). |
| `attempted_completed` | `VARCHAR` | 0.0% | Whether the offense was `Completed` or `Attempted`. |
| `location_name` | `VARCHAR` | 0.0% | Decoded NIBRS location type. |
| `weapon_types` | `VARCHAR` | 73.07% | Semicolon-delimited list of decoded weapon/force types, or null when none reported. |
| `bias_desc` | `VARCHAR` | 0.0% | Semicolon-delimited list of decoded NIBRS bias motivation descriptions. |
| `cleared_exceptionally` | `VARCHAR` | 0.0% | Decoded NIBRS exceptional clearance status. |
| `num_offenses` | `INTEGER` | 0.0% | Total Group A offenses attached to this `incident_id`. |
| `num_victims` | `INTEGER` | 0.0% | Total victim records attached to this `incident_id`. |
| `num_arrestees` | `INTEGER` | 0.0% | Total incident-linked arrestee records attached to this `incident_id`. |

## Known Biases, Caveats & Data Preparation

- **Non-NIBRS agencies:** Santa Rosa PD (`TX0311000`) and Los Indios PD (`TX0313800`) do not submit FBI NIBRS incident feeds (and Bayview, Rangerville, and newly incorporated Starbase do not have separate NIBRS municipal ORIs). Active traffic-enforcement records for Santa Rosa PD (582 stops in 2025), Los Indios PD (484 stops in 2025), and San Benito ISD PD (174 stops in 2025) are captured in `tcole-cameron-traffic-stops`.
- **Phased agency onboarding:** Agencies transitioned to NIBRS on different start dates (e.g., Los Fresnos PD Oct 2017; Harlingen/Port Isabel/SPI Jan 2018; Brownsville Mar 2018; CCSO/La Feria/Primera/Palm Valley Jan 2021; Constables Pct 1–5 and Indian Lake 2023–2025). Multi-year county totals should control for agency participation.
- **Straddling agency:** UTRGV PD (`TX1084100`, `straddles_county_line = true`) is headquartered in Edinburg (Hidalgo County) and patrols UTRGV campuses in Brownsville, Harlingen, and Port Isabel; FBI NIBRS does not split UTRGV incidents by campus.
- **Zero PII:** Contains no victim, offender, or officer names or street addresses.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Phased NIBRS onboarding: countywide incident counts jump artificially by +31% from 2020 (16,341) to 2021 (21,459) when Cameron County Sheriff's Office (`TX0310000`), La Feria PD, Primera PD, and full-year San Benito PD transitioned onto NIBRS. Constables Pct 1/4/5, Indian Lake PD, and La Feria ISD PD appear only in 2024–2025. Do not plot unadjusted pre-2021 countywide totals as a crime trend.
- Non-reporting agencies: `Santa Rosa PD` (`TX0311000`) and `Los Indios PD` (`TX0313800`) do not report to FBI NIBRS.
- County-line straddling: `UTRGV PD` (`TX1084100`, 826 rows, `straddles_county_line = true`) reports incidents across both Hidalgo County (Edinburg main campus) and Cameron County (Brownsville/Harlingen/Port Isabel campuses) under one ORI.
- `incident_hour` is `NULL` on 3,459 rows (~2.1%) where time of day was unreported upstream.
