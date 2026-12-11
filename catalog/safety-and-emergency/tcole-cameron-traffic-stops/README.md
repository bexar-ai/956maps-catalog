# TCOLE Racial Profiling & Motor Vehicle Traffic Stops — Cameron County (2011–2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tcole-cameron-traffic-stops/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for schema notes, join keys, and runnable DuckDB recipes.

## Overview

Mandated annual racial profiling reports (Tex. Code Crim. Proc. Art. 2B.0054) submitted to the Texas Commission on Law Enforcement (TCOLE) across 2011–2015 and 2019–2025 (451 agency-year records). Provides the broadest law enforcement agency coverage in Cameron County (40 Cameron-area filers in 2025 logging 81,136 stops), filling FBI NIBRS reporting gaps for Santa Rosa PD (582 stops in 2025), Los Indios PD (484 stops), and San Benito ISD PD (174 stops). Includes driver demographics, stop reason, roadway location, search reason, contraband hits, stop outcome, arrest basis, physical force injuries, and computed search/hit rates. All personal names, emails, and phone numbers (`Chief Administrator`, `report_officer`, `report_email`, `report_telephone`) have been strictly removed.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, ori, year, total_stops, search_conducted_yes, search_rate_pct, contraband_hit_rate_pct
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tcole-cameron-traffic-stops/tcole-cameron-traffic-stops.parquet')
WHERE year = 2025 AND total_stops > 0
ORDER BY total_stops DESC
LIMIT 20;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `year` | `BIGINT` | 0.0% | Reporting calendar year (2011–2015 and 2019–2025; 2016–2018 not published as bulk workbooks on TCOLE portal). |
| `ori` | `VARCHAR` | 29.05% | Mapped 9-character FBI ORI where the agency holds a verified Cameron/UTRGV ORI (null for TCOLE-only municipal fire marshals, DA office, or airport/ISD departments without an FBI ORI). |
| `department_number` | `VARCHAR` | 0.0% | 6-digit TCOLE agency department identifier (`061*` for Cameron County agencies). |
| `agency_name` | `VARCHAR` | 0.0% | Standardized agency name. |
| `agency_name_raw` | `VARCHAR` | 0.0% | Exact agency name as filed in the TCOLE workbook. |
| `county` | `VARCHAR` | 0.0% | Standardized catalog county tag (`Cameron`). |
| `reporting_county` | `VARCHAR` | 0.0% | TCOLE filing county (`Cameron`, or `Hidalgo` for UTRGV PD). |
| `zip_code` | `VARCHAR` | 2.22% | 5-digit agency headquarters ZIP code. |
| `filing_status` | `VARCHAR` | 0.0% | TCOLE filing tier (`Full`, `Exempt`, `Partial`, or numeric legacy Tier code). |
| `total_stops` | `DOUBLE` | 16.63% | Total motor vehicle traffic stops reported for the calendar year. |
| `sex_female` | `DOUBLE` | 33.04% | Attribute `sex_female` (DOUBLE). |
| `sex_male` | `DOUBLE` | 33.04% | Attribute `sex_male` (DOUBLE). |
| `race_alaska_native_american_indian` | `DOUBLE` | 24.61% | Attribute `race_alaska_native_american_indian` (DOUBLE). |
| `race_asian_pacific_islander` | `DOUBLE` | 24.61% | Attribute `race_asian_pacific_islander` (DOUBLE). |
| `race_black` | `DOUBLE` | 24.61% | Attribute `race_black` (DOUBLE). |
| `race_white` | `DOUBLE` | 24.61% | Attribute `race_white` (DOUBLE). |
| `race_hispanic_latino` | `DOUBLE` | 24.61% | Attribute `race_hispanic_latino` (DOUBLE). |
| `race_middle_eastern` | `DOUBLE` | 74.72% | Attribute `race_middle_eastern` (DOUBLE). |
| `race_known_yes` | `DOUBLE` | 16.63% | Attribute `race_known_yes` (DOUBLE). |
| `race_known_no` | `DOUBLE` | 16.63% | Attribute `race_known_no` (DOUBLE). |
| `reason_violation_of_law` | `DOUBLE` | 33.04% | Attribute `reason_violation_of_law` (DOUBLE). |
| `reason_preexisting_knowledge` | `DOUBLE` | 33.04% | Attribute `reason_preexisting_knowledge` (DOUBLE). |
| `reason_moving_traffic` | `DOUBLE` | 33.04% | Attribute `reason_moving_traffic` (DOUBLE). |
| `reason_vehicle_traffic` | `DOUBLE` | 33.04% | Attribute `reason_vehicle_traffic` (DOUBLE). |
| `location_city_street` | `DOUBLE` | 33.04% | Attribute `location_city_street` (DOUBLE). |
| `location_us_highway` | `DOUBLE` | 33.04% | Attribute `location_us_highway` (DOUBLE). |
| `location_county_road` | `DOUBLE` | 33.04% | Attribute `location_county_road` (DOUBLE). |
| `location_state_highway` | `DOUBLE` | 41.91% | Attribute `location_state_highway` (DOUBLE). |
| `location_private_other` | `DOUBLE` | 33.04% | Attribute `location_private_other` (DOUBLE). |
| `search_conducted_yes` | `DOUBLE` | 16.63% | Attribute `search_conducted_yes` (DOUBLE). |
| `search_conducted_no` | `DOUBLE` | 16.63% | Attribute `search_conducted_no` (DOUBLE). |
| `search_reason_consent` | `DOUBLE` | 33.04% | Attribute `search_reason_consent` (DOUBLE). |
| `search_reason_contraband_plain_view` | `DOUBLE` | 33.04% | Attribute `search_reason_contraband_plain_view` (DOUBLE). |
| `search_reason_probable_cause` | `DOUBLE` | 33.04% | Attribute `search_reason_probable_cause` (DOUBLE). |
| `search_reason_inventory` | `DOUBLE` | 33.04% | Attribute `search_reason_inventory` (DOUBLE). |
| `search_reason_incident_to_arrest` | `DOUBLE` | 33.04% | Attribute `search_reason_incident_to_arrest` (DOUBLE). |
| `contraband_discovered_yes` | `DOUBLE` | 33.04% | Attribute `contraband_discovered_yes` (DOUBLE). |
| `contraband_discovered_no` | `DOUBLE` | 33.04% | Attribute `contraband_discovered_no` (DOUBLE). |
| `contraband_drugs` | `DOUBLE` | 33.04% | Attribute `contraband_drugs` (DOUBLE). |
| `contraband_currency` | `DOUBLE` | 33.04% | Attribute `contraband_currency` (DOUBLE). |
| `contraband_weapons` | `DOUBLE` | 33.04% | Attribute `contraband_weapons` (DOUBLE). |
| `contraband_alcohol` | `DOUBLE` | 33.04% | Attribute `contraband_alcohol` (DOUBLE). |
| `contraband_stolen_property` | `DOUBLE` | 33.04% | Attribute `contraband_stolen_property` (DOUBLE). |
| `contraband_other` | `DOUBLE` | 33.04% | Attribute `contraband_other` (DOUBLE). |
| `result_verbal_warning` | `DOUBLE` | 41.91% | Attribute `result_verbal_warning` (DOUBLE). |
| `result_written_warning` | `DOUBLE` | 41.91% | Attribute `result_written_warning` (DOUBLE). |
| `result_citation` | `DOUBLE` | 25.5% | Attribute `result_citation` (DOUBLE). |
| `result_written_warning_and_arrest` | `DOUBLE` | 41.91% | Attribute `result_written_warning_and_arrest` (DOUBLE). |
| `result_citation_and_arrest` | `DOUBLE` | 25.5% | Attribute `result_citation_and_arrest` (DOUBLE). |
| `result_arrest` | `DOUBLE` | 25.5% | Attribute `result_arrest` (DOUBLE). |
| `arrest_penal_code` | `DOUBLE` | 33.04% | Attribute `arrest_penal_code` (DOUBLE). |
| `arrest_traffic` | `DOUBLE` | 33.04% | Attribute `arrest_traffic` (DOUBLE). |
| `arrest_city_ordinance` | `DOUBLE` | 33.04% | Attribute `arrest_city_ordinance` (DOUBLE). |
| `arrest_warrant` | `DOUBLE` | 33.04% | Attribute `arrest_warrant` (DOUBLE). |
| `physical_force_yes` | `DOUBLE` | 41.91% | Attribute `physical_force_yes` (DOUBLE). |
| `physical_force_no` | `DOUBLE` | 41.91% | Attribute `physical_force_no` (DOUBLE). |
| `physical_force_injury_suspect` | `DOUBLE` | 58.76% | Attribute `physical_force_injury_suspect` (DOUBLE). |
| `physical_force_injury_officer` | `DOUBLE` | 58.76% | Attribute `physical_force_injury_officer` (DOUBLE). |
| `physical_force_injury_both` | `DOUBLE` | 58.76% | Attribute `physical_force_injury_both` (DOUBLE). |
| `search_rate_pct` | `DOUBLE` | 47.01% | Percentage of traffic stops resulting in a search (`search_conducted_yes / total_stops * 100`). |
| `contraband_hit_rate_pct` | `DOUBLE` | 53.66% | Percentage of searches discovering contraband (`contraband_discovered_yes / search_conducted_yes * 100`). |
## Known Biases, Caveats & Data Preparation

- **Strict PII hygiene:** Upstream `Chief Administrator`, `report_chief_administrator_name`, `report_officer`, `report_email`, and `report_telephone` fields are completely dropped.
- **Upstream year gap:** TCOLE's public download portal hosts bulk Excel workbooks for 2011–2015 and 2019–2025; 2016–2018 legacy workbooks are not published on the portal.
- **NIBRS gap coverage:** Captures Santa Rosa PD, Los Indios PD, and San Benito ISD PD which do not submit FBI NIBRS feeds, as well as exempt filers (fire marshals, airport police, district attorney investigators).
- Pre-2019 Sandra Bland Act filings report fewer breakdown columns; post-2019 physical force and verbal/written warning columns are null for 2011–2015 rows.

## Official References & Provenance

- **Producer:** [Texas Commission on Law Enforcement (TCOLE)](https://www.tcole.texas.gov/content/racial-profiling-reports)
- **Authoritative source page:** [https://www.tcole.texas.gov/content/racial-profiling-reports](https://www.tcole.texas.gov/content/racial-profiling-reports)
- **License:** `other` ([Texas Public Information (Tex. Code Crim. Proc. Art. 2B.0054)](https://www.tcole.texas.gov/content/racial-profiling-reports))
- **Native CRS:** Non-spatial tabular Parquet (Cameron County AOI bbox `[-97.92, 25.82, -97.10, 26.44]`)

## Known Upstream Notes

- Normalized `agency_name` double-space typos (`Palm Valley Police  Dept.` -> `Palm Valley Police Dept.`), broken apostrophe casing (`Sheriff'S`/`Marshal'S` -> `Sheriff's`/`Marshal's`), and inconsistent ISD/Department variants (92 rows standardized).
- Backfilled `total_stops` from the exact sum of the 6 `race_*` breakdown columns for 74 2011–2015 rows where TCOLE left `total_stops` blank despite reporting race totals; backfilled `ori` via `department_number` (NULL ORIs reduced from 166 to 131).
- Upstream TCOLE archive caveats: reporting years **2016–2018** are absent from TCOLE's public release (series spans 2011–2015 and 2019–2025), and `filing_status` uses legacy numeric Tier codes (`1`–`4`) in 2011–2015 vs text labels (`Full`/`Exempt`) in 2019–2025.
