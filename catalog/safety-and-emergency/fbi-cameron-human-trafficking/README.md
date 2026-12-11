# FBI Human Trafficking Offenses — Cameron County (2014–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/fbi-cameron-human-trafficking/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

FBI Crime Data Explorer specialty extract (`HT_2013-2025.csv`) filtered to Cameron County and UTRGV law enforcement ORIs.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT ori, agency_name, year, count(*) AS records FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-human-trafficking/fbi-cameron-human-trafficking.parquet') GROUP BY 1, 2, 3 ORDER BY year DESC;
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
| `pub_agency_unit` | `INTEGER` | 100.0% | Attribute `pub_agency_unit` (VARCHAR). |
| `agency_type_name` | `VARCHAR` | 0.0% | Attribute `agency_type_name` (VARCHAR). |
| `state_abbr` | `VARCHAR` | 0.0% | Attribute `state_abbr` (VARCHAR). |
| `state_name` | `VARCHAR` | 0.0% | Attribute `state_name` (VARCHAR). |
| `division_name` | `VARCHAR` | 0.0% | Attribute `division_name` (VARCHAR). |
| `county_name` | `VARCHAR` | 0.0% | Attribute `county_name` (VARCHAR). |
| `region_name` | `VARCHAR` | 0.0% | Attribute `region_name` (VARCHAR). |
| `population_group_code` | `VARCHAR` | 0.0% | Attribute `population_group_code` (VARCHAR). |
| `population_group_desc` | `VARCHAR` | 0.0% | Attribute `population_group_desc` (VARCHAR). |
| `offense_subcat_id` | `VARCHAR` | 0.0% | Attribute `offense_subcat_id` (VARCHAR). |
| `offense_name` | `VARCHAR` | 0.0% | Attribute `offense_name` (VARCHAR). |
| `offense_subcat_name` | `VARCHAR` | 0.0% | Attribute `offense_subcat_name` (VARCHAR). |
| `actual_count` | `BIGINT` | 0.0% | Attribute `actual_count` (VARCHAR). |
| `unfounded_count` | `BIGINT` | 90.48% | Attribute `unfounded_count` (VARCHAR). |
| `cleared_count` | `BIGINT` | 0.0% | Attribute `cleared_count` (VARCHAR). |
| `juvenile_cleared_count` | `BIGINT` | 0.0% | Attribute `juvenile_cleared_count` (VARCHAR). |
| `year` | `BIGINT` | 0.0% | Reporting calendar year. |
## Known Biases, Caveats & Data Preparation

- Reflects voluntarily reported FBI specialty extract records for Cameron County agencies; sparse counts do not imply zero underlying occurrences.

## Official References & Provenance

- **Producer:** [Federal Bureau of Investigation (FBI CJIS / Crime Data Explorer)](https://cde.ucr.cjis.gov/)
- **Authoritative source page:** [https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads](https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads)
- **License:** `CC0-1.0` ([U.S. Federal Public Domain (17 U.S.C. § 105)](https://www.usa.gov/government-copyright))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Dropped redundant duplicate `ori_1` column, converted literal `'NULL'`/`'N/A'`/`'None'` strings to SQL `NULL`, and cast `actual_count`, `unfounded_count`, `cleared_count`, and `juvenile_cleared_count` to 64-bit integers (`BIGINT`).
