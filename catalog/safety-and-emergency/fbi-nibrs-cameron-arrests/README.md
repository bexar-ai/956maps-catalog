# FBI NIBRS Arrests (Group A & Group B) — All Cameron County Agencies (2018–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-nibrs-cameron-arrests/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Arrestee-level FBI NIBRS records (2018–2025) combining both Group A incident-linked arrestees and Group B arrest-only records (such as DWI, disorderly conduct, liquor law violations, and trespassing) across 26 reporting Cameron County and UTRGV law enforcement ORIs. Includes arrest date, arrest type, decoded offense, arrestee age/sex/race/ethnicity, residency code, and weapons.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, arrest_group, offense_name, count(*) AS arrests
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-arrests/fbi-nibrs-cameron-arrests.parquet')
WHERE year = 2025
GROUP BY 1, 2, 3
ORDER BY arrests DESC
LIMIT 20;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI Originating Agency Identifier (ORI); primary Parquet sort key. |
| `agency_name` | `VARCHAR` | 0.0% | Canonical FBI agency name. |
| `agency_type` | `VARCHAR` | 0.0% | FBI agency classification. |
| `municipality` | `VARCHAR` | 0.0% | Normalized Cameron County municipality or institutional label. |
| `counties` | `VARCHAR` | 0.0% | Texas county coverage (`CAMERON` or `CAMERON, HIDALGO` for UTRGV PD). |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `straddles_county_line` | `BOOLEAN` | 0.0% | True for UTRGV PD (`TX1084100`). |
| `arrestee_id` | `BIGINT` | 0.0% | Unique FBI NIBRS arrestee record identifier. |
| `incident_id` | `BIGINT` | 0.0% | Parent NIBRS `incident_id` for Group A arrests (null for Group B arrests). |
| `arrest_date` | `DATE` | 0.0% | Calendar date of arrest (`YYYY-MM-DD`). |
| `year` | `INTEGER` | 0.0% | Calendar year of arrest (2018–2025). |
| `month` | `INTEGER` | 0.0% | Calendar month (1–12) of arrest. |
| `arrest_group` | `VARCHAR` | 0.0% | NIBRS arrest group (`Group A` or `Group B`). |
| `arrest_type` | `VARCHAR` | 0.0% | Decoded NIBRS arrest type (`On-View Arrest`, `Summoned/Cited`, `Taken Into Custody`). |
| `offense_code` | `VARCHAR` | 0.0% | Standard 3-character FBI NIBRS offense code. |
| `offense_name` | `VARCHAR` | 0.0% | Decoded FBI NIBRS offense description. |
| `offense_category` | `VARCHAR` | 0.0% | Decoded FBI NIBRS offense category. |
| `crime_against` | `VARCHAR` | 0.0% | NIBRS target classification (`Person`, `Property`, `Society`, or `Not a Crime`). |
| `age_num` | `INTEGER` | 0.0% | Arrestee age in years (null if unknown). |
| `sex_code` | `VARCHAR` | 0.0% | Arrestee sex code (`M`, `F`, `U`). |
| `race_desc` | `VARCHAR` | 0.0% | Decoded arrestee race description. |
| `ethnicity_desc` | `VARCHAR` | 0.0% | Decoded arrestee ethnicity description. |
| `resident_code` | `VARCHAR` | 24.3% | Agency jurisdiction residency indicator (`R` resident, `N` non-resident, `U` unknown). |
| `weapon_types` | `VARCHAR` | 0.33% | Semicolon-delimited list of decoded arrestee weapons, or null when unarmed/unreported. |
## Known Biases, Caveats & Data Preparation

- Combines NIBRS Group A arrestees (`incident_id` populated) and Group B arrestees (`incident_id` null).
- Santa Rosa PD (`TX0311000`) and Los Indios PD (`TX0313800`) do not report NIBRS; see `tcole-cameron-traffic-stops` for their 2025 traffic stop and arrest summaries.
- UTRGV PD (`TX1084100`, `straddles_county_line = true`) spans Cameron and Hidalgo county campuses.
- Zero PII: contains no arrestee names, booking numbers, or street addresses.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Filtered out 116 partial-year 2026 arrests (`2026-01-01` to `2026-02-25`) so the archive aligns cleanly with the complete 2018–2025 window (45,245 arrests) and `fbi-nibrs-cameron-incidents`.
- Upstream NIBRS coverage caveats: `Santa Rosa PD` (`TX0311000`) and `Los Indios PD` (`TX0313800`) never report NIBRS; `UTRGV PD` (`TX1084100`, `straddles_county_line = true`) combines Hidalgo (Edinburg) and Cameron County campuses; `resident_code` is `NULL` on ~24.3% of records upstream.
