# FBI Hate Crime Statistics — Cameron County Agencies (1992–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-cameron-hate-crimes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Incident-level bias-motivated offenses reported by Cameron County and UTRGV law enforcement agencies to the FBI Hate Crime Statistics Program (1992–2025). Includes offense category, location type, bias motivation description, victim and offender counts, and offender demographic attributes.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, bias_desc, count(*) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-hate-crimes/fbi-cameron-hate-crimes.parquet')
GROUP BY 1, 2
ORDER BY incidents DESC;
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
| `incident_id` | `BIGINT` | 0.0% | FBI hate crime incident identifier. |
| `incident_date` | `TIMESTAMP` | 0.0% | Calendar date of incident (`YYYY-MM-DD`). |
| `year` | `INTEGER` | 0.0% | Reporting calendar year. |
| `data_year` | `INTEGER` | 0.0% | Original FBI reporting calendar year. |
| `population_group_description` | `VARCHAR` | 0.0% | FBI population group tier description. |
| `offense_name` | `VARCHAR` | 0.0% | Reported criminal offense description(s). |
| `location_name` | `VARCHAR` | 0.0% | Location type where the incident occurred. |
| `bias_desc` | `VARCHAR` | 0.0% | Reported bias motivation description(s). |
| `victim_types` | `VARCHAR` | 0.0% | Victim classification(s) (e.g., Individual, Business, Government). |
| `victim_count` | `INTEGER` | 0.0% | Total victim count. |
| `adult_victim_count` | `INTEGER` | 28.57% | Adult victim count. |
| `juvenile_victim_count` | `INTEGER` | 30.16% | Juvenile victim count. |
| `total_individual_victims` | `INTEGER` | 0.0% | Total individual human victims. |
| `total_offender_count` | `INTEGER` | 0.0% | Total known offender count. |
| `adult_offender_count` | `INTEGER` | 50.79% | Adult offender count. |
| `juvenile_offender_count` | `INTEGER` | 50.79% | Juvenile offender count. |
| `offender_race` | `VARCHAR` | 0.0% | Reported offender race. |
| `offender_ethnicity` | `VARCHAR` | 0.0% | Reported offender ethnicity. |
| `multiple_offense` | `VARCHAR` | 0.0% | Multiple offense indicator (`S` single / `M` multiple). |
| `multiple_bias` | `VARCHAR` | 0.0% | Multiple bias indicator (`S` single / `M` multiple). |

## Known Biases, Caveats & Data Preparation

- Reflects only bias-motivated incidents reported to and classified as hate crimes by participating agencies; underreporting varies across jurisdictions and years.
- Contains zero personally identifiable information (no victim or offender names or street addresses).
- Non-NIBRS agencies (Santa Rosa PD, Los Indios PD) do not submit recent NIBRS hate crime records.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)
