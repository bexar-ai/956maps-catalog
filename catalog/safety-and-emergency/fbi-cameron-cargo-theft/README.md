# FBI Cargo Theft Offenses — Cameron County (2016–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-cameron-cargo-theft/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

FBI Crime Data Explorer specialty extract (`CT_2013_2025.csv`) filtered to Cameron County and UTRGV law enforcement ORIs.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT ori, agency_name, year, count(*) AS records FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-cargo-theft/fbi-cameron-cargo-theft.parquet') GROUP BY 1, 2, 3 ORDER BY year DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ori` | `VARCHAR` | 0.0% | 9-character FBI Originating Agency Identifier (ORI). |
| `agency_name` | `VARCHAR` | 0.0% | Canonical FBI agency name. |
| `agency_type` | `VARCHAR` | 0.0% | Attribute `agency_type` (VARCHAR). |
| `municipality` | `VARCHAR` | 0.0% | Attribute `municipality` (VARCHAR). |
| `counties` | `VARCHAR` | 0.0% | Attribute `counties` (VARCHAR). |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `straddles_county_line` | `BOOLEAN` | 0.0% | Attribute `straddles_county_line` (BOOLEAN). |
| `data_year` | `BIGINT` | 0.0% | Attribute `data_year` (VARCHAR). |
| `pub_agency_name` | `VARCHAR` | 0.0% | Attribute `pub_agency_name` (VARCHAR). |
| `pub_agency_unit` | `VARCHAR` | 96.67% | Attribute `pub_agency_unit` (VARCHAR). |
| `agency_type_name` | `VARCHAR` | 0.0% | Attribute `agency_type_name` (VARCHAR). |
| `state_abbr` | `VARCHAR` | 0.0% | Attribute `state_abbr` (VARCHAR). |
| `state_name` | `VARCHAR` | 0.0% | Attribute `state_name` (VARCHAR). |
| `division_name` | `VARCHAR` | 0.0% | Attribute `division_name` (VARCHAR). |
| `county_name` | `VARCHAR` | 0.0% | Attribute `county_name` (VARCHAR). |
| `region_name` | `VARCHAR` | 0.0% | Attribute `region_name` (VARCHAR). |
| `population_group_code` | `VARCHAR` | 0.0% | Attribute `population_group_code` (VARCHAR). |
| `population_group_desc` | `VARCHAR` | 0.0% | Attribute `population_group_desc` (VARCHAR). |
| `offense_code` | `VARCHAR` | 0.0% | Attribute `offense_code` (VARCHAR). |
| `offense_name` | `VARCHAR` | 0.0% | Attribute `offense_name` (VARCHAR). |
| `offender_race` | `VARCHAR` | 23.33% | Attribute `offender_race` (VARCHAR). |
| `offender_ethnicity` | `VARCHAR` | 23.33% | Attribute `offender_ethnicity` (VARCHAR). |
| `offender_age` | `VARCHAR` | 23.33% | Attribute `offender_age` (VARCHAR). |
| `offender_sex` | `VARCHAR` | 23.33% | Attribute `offender_sex` (VARCHAR). |
| `victim_type_code` | `VARCHAR` | 0.0% | Attribute `victim_type_code` (VARCHAR). |
| `victim_type_name` | `VARCHAR` | 0.0% | Attribute `victim_type_name` (VARCHAR). |
| `location_code` | `VARCHAR` | 0.0% | Attribute `location_code` (VARCHAR). |
| `location_name` | `VARCHAR` | 0.0% | Attribute `location_name` (VARCHAR). |
| `weapon_code` | `VARCHAR` | 92.22% | Attribute `weapon_code` (VARCHAR). |
| `weapon_name` | `VARCHAR` | 92.22% | Attribute `weapon_name` (VARCHAR). |
| `prop_desc_code` | `VARCHAR` | 0.0% | Attribute `prop_desc_code` (VARCHAR). |
| `prop_desc_name` | `VARCHAR` | 0.0% | Attribute `prop_desc_name` (VARCHAR). |
| `stolen_value` | `DOUBLE` | 0.0% | Attribute `stolen_value` (VARCHAR). |
| `recovered_value` | `DOUBLE` | 0.0% | Attribute `recovered_value` (VARCHAR). |
| `recovered_flag` | `VARCHAR` | 0.0% | Attribute `recovered_flag` (VARCHAR). |
| `date_recovered` | `VARCHAR` | 85.0% | Attribute `date_recovered` (VARCHAR). |
| `year` | `BIGINT` | 0.0% | Reporting calendar year. |
## Known Biases, Caveats & Data Preparation

- Reflects voluntarily reported FBI specialty extract records for Cameron County agencies; sparse counts do not imply zero underlying occurrences.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Dropped redundant duplicate join columns (`ori_1, prop_desc_code_1`), deduplicated 4 exact duplicate rows (184 -> 180), converted literal `'NULL'`/`'N/A'`/`'None'` strings to SQL `NULL`, and cast `stolen_value` and `recovered_value` to `DOUBLE`.
