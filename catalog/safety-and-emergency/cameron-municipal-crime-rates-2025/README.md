# Cameron County Municipal & Unincorporated Crime Rates (2025)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/cameron-municipal-crime-rates-2025/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

## Overview

Countywide policing choropleth combining 2025 Texas DPS 'Crime in Texas' agency statistics and 2025 TCOLE traffic stop totals with authoritative Cameron County GIS municipal boundaries (19 incorporated cities including Starbase, incorporated May 2025) and the derived Unincorporated Cameron County polygon served by the Cameron County Sheriff's Office (`TX0310000`). Explicitly tracks reporting completeness in `reporting_status` for non-NIBRS agencies (Santa Rosa PD, Los Indios PD) and sheriff-served small/newly incorporated towns (Bayview, Rangerville, Starbase).

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT municipality, agency_name, population, offenses, rate_per_100k, clearance_pct, tcole_2025_stops, reporting_status
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/cameron-municipal-crime-rates-2025/cameron-municipal-crime-rates-2025.parquet')
ORDER BY rate_per_100k DESC NULLS LAST;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `municipality` | `VARCHAR` | 0.0% | Municipality name (19 Cameron County cities incl. Starbase, or `Unincorporated Cameron County`). |
| `jurisdiction_type` | `VARCHAR` | 0.0% | Jurisdiction tier (`Principal City`, `Municipality`, or `Unincorporated County`). |
| `ori` | `VARCHAR` | 15.0% | 9-character FBI/DPS Originating Agency Identifier (null for Bayview, Rangerville, and Starbase which have no municipal ORI). |
| `agency_name` | `VARCHAR` | 0.0% | Primary police department or Cameron County Sheriff's Office serving the polygon. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `year` | `BIGINT` | 0.0% | Reporting calendar year (`2025`). |
| `population` | `BIGINT` | 0.0% | 2025 Texas DPS service population (or Cameron County GIS population for non-DPS municipalities). |
| `offenses` | `DOUBLE` | 25.0% | Total 2025 Index Crime offenses reported to Texas DPS. |
| `rate_per_100k` | `DOUBLE` | 25.0% | 2025 Index Crime rate per 100,000 residents (primary choropleth metric). |
| `clearances` | `DOUBLE` | 25.0% | Total 2025 Index Crime clearances. |
| `clearance_pct` | `DOUBLE` | 30.0% | Percent of reported offenses cleared (`NULL` when `offenses = 0`, e.g., Indian Lake, to avoid divide-by-zero `0.0%`). |
| `arrests` | `DOUBLE` | 25.0% | Total 2025 Index Crime arrests. |
| `months_reported` | `DOUBLE` | 25.0% | Months submitted to Texas DPS in 2025. |
| `violent_offenses` | `DOUBLE` | 25.0% | 2025 violent Index offenses (`murder + rape + robbery + aggravated_assault`). |
| `property_offenses` | `DOUBLE` | 25.0% | 2025 property Index offenses (`burglary + larceny + auto_theft`). |
| `murder` | `DOUBLE` | 25.0% | 2025 murder and non-negligent manslaughter offenses. |
| `rape` | `DOUBLE` | 25.0% | 2025 rape offenses. |
| `robbery` | `DOUBLE` | 25.0% | 2025 robbery offenses. |
| `aggravated_assault` | `DOUBLE` | 25.0% | 2025 aggravated assault offenses. |
| `burglary` | `DOUBLE` | 25.0% | 2025 burglary offenses. |
| `larceny` | `DOUBLE` | 25.0% | 2025 larceny-theft offenses. |
| `auto_theft` | `DOUBLE` | 25.0% | 2025 motor vehicle theft offenses. |
| `arson` | `DOUBLE` | 25.0% | 2025 arson offenses. |
| `human_trafficking` | `DOUBLE` | 25.0% | 2025 human trafficking offenses. |
| `family_violence` | `DOUBLE` | 25.0% | 2025 family violence incidents from DPS supplemental tab. |
| `sexual_assault` | `DOUBLE` | 50.0% | 2025 sexual assault incidents from DPS supplemental tab. |
| `hate_crime` | `DOUBLE` | 80.0% | 2025 hate crime incidents from DPS supplemental tab. |
| `tcole_2025_stops` | `DOUBLE` | 15.0% | 2025 total motor vehicle traffic stops reported to TCOLE. |
| `area_sq_miles` | `DOUBLE` | 0.0% | Polygon area in square miles computed in Texas South State Plane (`EPSG:2279`). |
| `reporting_status` | `VARCHAR` | 0.0% | 2025 reporting completeness (`Full 12-Month DPS UCR`, `Partial DPS UCR`, `TCOLE Only (Non-NIBRS)`, or `County Sheriff / No Municipal ORI`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (POLYGON) stored in WGS84 (`EPSG:4326`). |
| `rate_per_100k_annualized` | `DOUBLE` | 25.0% | Crime rate per 100,000 residents annualized to 12 months (`rate_per_100k * 12 / months_reported`) so partial-year reporters (Rancho Viejo 9 mo, Laguna Vista 11 mo, Indian Lake 11 mo) are comparable to 12-month reporters. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |
## Known Biases, Caveats & Data Preparation

- **Tourism & commuter denominator effect:** Resort and highway-corridor municipalities (notably South Padre Island, which has ~2,077 resident population but millions of annual visitors) exhibit elevated per-100k resident crime rates because DPS divides all incidents by permanent resident population.
- **Non-NIBRS & sheriff-served towns:** Santa Rosa PD (`TX0311000`) and Los Indios PD (`TX0313800`) did not submit 2025 DPS UCR counts (`reporting_status = 'TCOLE Only (Non-NIBRS)'`, with TCOLE traffic stop totals preserved). Bayview, Rangerville, and Starbase (incorporated May 2025) have no standalone municipal ORI and are represented with null DPS rates (`reporting_status = 'County Sheriff / No Municipal ORI'`).
- Unincorporated Cameron County geometry is computed as Census TIGERweb Cameron County boundary minus the dissolved union of all 19 Cameron County GIS city polygons.

## Official References & Provenance

- **Producer:** [Texas Department of Public Safety / Cameron County GIS / US Census Bureau](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **Authoritative source page:** [https://www.dps.texas.gov/section/crime-records/crime-texas](https://www.dps.texas.gov/section/crime-records/crime-texas)
- **License:** `other` ([Texas Public Government Statistical & Municipal GIS Data](https://www.dps.texas.gov/section/crime-records/crime-texas))
- **Native CRS:** `EPSG:4326` (WGS84)

## Known Upstream Notes

- Verified all 15 reporting agencies satisfy `rate_per_100k = round(offenses / population * 100000, 1)`, `violent_offenses = murder + rape + robbery + aggravated_assault`, `property_offenses = burglary + larceny + auto_theft`, and `offenses = violent_offenses + property_offenses + arson + human_trafficking` (county population sum = 433,960).
- Added `rate_per_100k_annualized` to adjust partial-year 2025 reporters (`Rancho Viejo` 9 mo: 278.6 -> 371.5 annualized; `Laguna Vista` 11 mo: 337.0 -> 367.6 annualized; `Indian Lake` 11 mo: 0.0) and set `clearance_pct = NULL` for `Indian Lake` (`offenses = 0`).
- Sheriff contract & Starbase handling: `Bayview` (pop 475), `Rangerville` (pop 255), and `Starbase` (pop 500, incorporated May 2025) contract law enforcement through the Cameron County Sheriff's Office (`TX0310000`); their rows have `NULL` agency counts while Sheriff offenses (1,071) are normalized against the unincorporated population denominator (95,770).
- Non-reporting & special-jurisdiction omissions: `Santa Rosa` (`TX0311000`) and `Los Indios` (`TX0313800`) do not report 2025 NIBRS/UCR offenses (`NULL`), and non-municipal Cameron County ORIs (UTRGV PD `TX1084100`, Port of Brownsville PD `TX0313400`, 6 ISD PDs, Constables Pct 1–5, and Cameron County Park Rangers) have no municipal polygon and are excluded from municipal totals.
- Upstream Cameron County GIS municipal polygons overlap slightly between `Brownsville` and `Port Isabel` (0.911 sq mi) and `Harlingen` and `Primera` (0.014 sq mi).
