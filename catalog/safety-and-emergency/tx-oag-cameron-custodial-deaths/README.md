# Texas OAG Custodial Deaths Report — Cameron County (2005–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-oag-cameron-custodial-deaths/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Statutory custodial death filings submitted to the Texas Office of the Attorney General (Tex. Code Crim. Proc. Art. 49.18) for Cameron County (2005–2025). Deduplicates Socrata revision rows (`ypvi-69jj`, `current_version = 1`) and enriches each record with structured manner/means of death, custody type, facility category, and demographic fields from the Texas Justice Initiative cleaned mirror. All personal decedent names, dates of birth, and filer contact information are strictly removed.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, manner_of_death, count(*) AS deaths
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-custodial-deaths/tx-oag-cameron-custodial-deaths.parquet')
GROUP BY 1, 2
ORDER BY deaths DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `record_id` | `VARCHAR` | 0.0% | Texas OAG Custodial Death Report identifier (`cdr_cdr_name`). |
| `ori` | `VARCHAR` | 6.25% | Mapped 9-character FBI ORI where applicable. |
| `agency_name` | `VARCHAR` | 0.0% | Reporting law enforcement or custodial agency name. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `death_date` | `DATE` | 0.0% | Calendar date of death (`YYYY-MM-DD`). |
| `year` | `BIGINT` | 0.0% | Calendar year of death. |
| `death_year` | `BIGINT` | 0.0% | Calendar year of death (alias matching statewide schema). |
| `report_date` | `DATE` | 0.0% | Date report was filed with Texas OAG (`YYYY-MM-DD`). |
| `manner_of_death` | `VARCHAR` | 1.56% | Classified manner of death (e.g., `NATURAL CAUSES`, `HOMICIDE`, `SUICIDE`, `ACCIDENTAL`). |
| `means_of_death` | `VARCHAR` | 1.56% | Means or cause of death (e.g., `FIREARM`, `MEDICAL`, `HANGING`). |
| `type_of_custody` | `VARCHAR` | 1.56% | Custody stage (`COUNTY JAIL`, `POLICE CUSTODY (PRE-BOOKING)`, `MUNICIPAL JAIL`, etc.). |
| `age` | `DOUBLE` | 1.56% | Decedent age in years (all personal names and DOBs removed). |
| `race` | `VARCHAR` | 1.56% | Reported decedent race/ethnicity. |
| `sex` | `VARCHAR` | 1.56% | Reported decedent sex. |
| `location_city` | `VARCHAR` | 1.56% | Municipality of death location. |
| `death_location_type` | `VARCHAR` | 1.56% | Category of location where death occurred. |
| `type_of_offense` | `VARCHAR` | 34.38% | Underlying offense category associated with custody. |
| `days_from_custody_to_death` | `DOUBLE` | 1.56% | Days elapsed between custody intake and death. |
| `version_number` | `BIGINT` | 0.0% | Highest Socrata OAG report revision number retained. |
| `source_match` | `VARCHAR` | 0.0% | Provenance flag (`OAG Socrata + TJI Enriched`, `OAG Socrata Only`, or `TJI Only`). |
## Known Biases, Caveats & Data Preparation

- **Strict PII hygiene:** All decedent names (`first_name`, `middle_name`, `last_name`, `name_full`), dates of birth, reporter names/emails/phones, and free-text narratives have been stripped.
- Socrata `ypvi-69jj` contains multiple amendment rows per report; this mirror deduplicates to the latest `current_version` per `record_id`.
- Records filed after the latest Texas Justice Initiative cleaned CSV snapshot appear with `source_match = 'OAG Socrata Only'` and null TJI enrichment columns.

## Official References & Provenance

- **Producer:** [Texas Office of the Attorney General / Texas Justice Initiative](https://www.texasattorneygeneral.gov/)
- **Authoritative source page:** [https://data.texas.gov/dataset/ypvi-69jj](https://data.texas.gov/dataset/ypvi-69jj)
- **License:** `other` ([Texas Public Information (Texas OAG Art. 49.18, enriched via Texas Justice Initiative)](https://www.texasattorneygeneral.gov/))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Backfilled `ori = 'TX0310000'` for 24 `Cameron County Sheriff's Dept.` records (NULL ORIs reduced from 28 to 4; remaining 4 NULL rows are state/out-of-county agencies such as TDCJ OIG, TX DPS, Cameron County DA, and Milam County Sheriff).
- Parsed `death_date` and `report_date` to ISO `DATE` and dropped 4 100%-null upstream columns (`custody_facility_type, location_zip, pre_existing_medical_condition, who_caused_death`).
