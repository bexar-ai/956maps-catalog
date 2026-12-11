# Texas OAG Officer-Involved Shootings — Cameron County (2015–2024)

**[Open in data browser](https://956maps.com/#/safety-and-emergency/tx-oag-cameron-officer-shootings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

## Overview

Geocoded incident-level use-of-force records (2015–2024) covering all 25 reported Cameron County officer-involved shootings (`shot_civilians.csv` [22 records] and `shot_officers.csv` [3 records]) across Brownsville PD, Harlingen PD, Cameron County Sheriff's Office, San Benito PD, Constables Precincts 3 & 5, Cameron County Park Rangers, and Texas DPS. Every record is strictly scrubbed of officer/civilian/filer names, emails, and raw street addresses, retaining only WGS84 coordinates, city/ZIP, geocode provenance, agency, harm outcome, and aggregate demographic/weapon fields.

Current row counts, file sizes, and sync timestamps are maintained programmatically in `collection.json` (`table:row_count` and `updated`).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, shoot_type, injured_or_deceased, count(*) AS incidents
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-officer-shootings/tx-oag-cameron-officer-shootings.parquet')
GROUP BY 1, 2, 3
ORDER BY incidents DESC;
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ois_report_no` | `VARCHAR` | 0.0% | Texas OAG Officer-Involved Shooting report number (synthetic key if blank in legacy filings). |
| `shoot_type` | `VARCHAR` | 0.0% | Incident direction (`Civilian Shot by Officer` or `Officer Shot by Civilian`). |
| `incident_date` | `DATE` | 0.0% | Incident date parsed to ISO `DATE`. |
| `incident_year` | `BIGINT` | 0.0% | Calendar year of incident (alias matching statewide schema). |
| `ori` | `VARCHAR` | 4.0% | Mapped 9-character FBI ORI for the primary agency where applicable. |
| `agency_name` | `VARCHAR` | 0.0% | Primary reporting law enforcement agency. |
| `county` | `VARCHAR` | 0.0% | Standardized county name (`Cameron`). |
| `agency_count` | `BIGINT` | 0.0% | Number of law enforcement agencies listed on the report. |
| `injured_or_deceased` | `VARCHAR` | 0.0% | Harm outcome for the shot individual (`Deceased`, `Injured`, or `Unknown`). |
| `incident_city` | `VARCHAR` | 0.0% | Municipality of incident. |
| `incident_zip` | `VARCHAR` | 0.0% | 5-digit ZIP code of incident. |
| `incident_result_of` | `VARCHAR` | 12.0% | Call or encounter type leading to the shooting. |
| `deadly_weapon` | `VARCHAR` | 0.0% | Whether civilian was reported carrying a deadly weapon. |
| `weapon_category` | `VARCHAR` | 0.0% | Standardized weapon category. |
| `officer_on_duty` | `VARCHAR` | 12.0% | Whether involved officer was on duty. |
| `multiple_officers_involved` | `VARCHAR` | 12.0% | Whether more than one officer discharged a firearm. |
| `num_officers_recorded` | `BIGINT` | 0.0% | Number of involved officers recorded on the report. |
| `civilian_age` | `BIGINT` | 0.0% | Age of involved civilian in years (all names removed). |
| `civilian_race` | `VARCHAR` | 0.0% | Reported race/ethnicity of involved civilian. |
| `civilian_gender` | `VARCHAR` | 0.0% | Reported gender of involved civilian. |
| `officer_age` | `DOUBLE` | 4.0% | Age of primary involved officer in years (all names removed). |
| `officer_race` | `VARCHAR` | 0.0% | Reported race/ethnicity of primary involved officer. |
| `officer_gender` | `VARCHAR` | 4.0% | Reported gender of primary involved officer. |
| `geocode_source` | `VARCHAR` | 0.0% | Geocoding provenance (`US Census Geocoder`, `ArcGIS Geocoder`, `Cameron ZIP Centroid`, or `Cameron City Centroid`). |
| `latitude` | `DOUBLE` | 0.0% | Privacy-generalized WGS84 latitude rounded to 3 decimal places (~110 m block-level precision). |
| `longitude` | `DOUBLE` | 0.0% | Privacy-generalized WGS84 longitude rounded to 3 decimal places (~110 m block-level precision). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (POINT) stored in WGS84 (`EPSG:4326`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) enabling row-group pruning. |
## Known Biases, Caveats & Data Preparation

- **Strict PII hygiene:** Removed all civilian names, officer names, reporting-officer names/emails, media links, and raw street house numbers.
- Statutory Texas OIS reporting covers shootings resulting in injury or death since September 2015; discharges causing no injury are excluded by statute.
- Coordinates are geocoded from OAG incident addresses with exact provenance recorded in `geocode_source`.

## Official References & Provenance

- **Producer:** [Texas Office of the Attorney General / Texas Justice Initiative](https://texasjusticeinitiative.org/)
- **Authoritative source page:** [https://oag.my.site.com/oisreports/apex/OISReportsPage](https://oag.my.site.com/oisreports/apex/OISReportsPage)
- **License:** `other` ([Texas Statutory Public Records (Texas OAG Art. 2A.206/2A.207, cleaned by Texas Justice Initiative)](https://www.texasattorneygeneral.gov/))
- **Native CRS:** `EPSG:4326` (WGS84)

## Known Upstream Notes

- Privacy generalization: coordinates (`latitude`, `longitude`, `geometry`) are rounded to 3 decimal places (~110 m block-level precision) rather than exact US Census Geocoder rooftop coordinates so private residences cannot be reverse-geocoded from incident date and civilian demographics. All 25/25 generalized points are verified inside Cameron County.
- Corrected upstream Texas OAG city typo `BROWSNVILLE` -> `BROWNSVILLE` (`OIS-00004342`), cast `incident_date` to `DATE`, and dropped the duplicate `year` column (retaining `incident_year`).
- Upstream geocoding & boundary caveats: 5 of 25 incidents geocode outside incorporated municipal boundaries in `cameron-cities-2026` despite listing a postal city (unincorporated ETJ or address-range offset), 3 of 25 fall across a neighboring ZCTA boundary relative to `incident_zip`, and 1 record (`OIS-00003177`) fell back to a ZIP centroid.
