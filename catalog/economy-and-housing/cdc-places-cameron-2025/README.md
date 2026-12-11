# CDC PLACES 2025 Chronic Disease, Preventive Care & Health Outcomes by Census Tract (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/cdc-places-cameron-2025/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Centers for Disease Control and Prevention (CDC) PLACES 2025 model-based small-area health estimates across 119 populated Census tracts in Cameron County, Texas, pivoted wide and joined onto Census Tract polygons. Captures Rio Grande Valley public health priorities including diabetes (tract mean 19.4%, up to 30.3%), obesity (41.0%), lack of health insurance (36.6%, up to 54.6%), high blood pressure (35.0%), mental health, and preventive screenings.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/cdc-places-cameron-2025/cdc-places-cameron-2025.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `tract_geoid` | `VARCHAR` | 0.0% | 11-digit Census Tract GEOID (source field `tract_geoid`). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT` | `VARCHAR` | 0.0% | Source attribute `TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `total_population` | `BIGINT` | 0.0% | Total tract population (source field `total_population`). |
| `adult_pop_18plus` | `BIGINT` | 0.0% | Adult population age 18+ (source field `adult_pop_18plus`). |
| `access2_pct` | `DOUBLE` | 0.0% | Current lack of health insurance among adults aged 18-64 years (Prevention, crude prevalence %) (source field `access2_pct`). |
| `arthritis_pct` | `DOUBLE` | 0.0% | Arthritis among adults (Health Outcomes, crude prevalence %) (source field `arthritis_pct`). |
| `binge_pct` | `DOUBLE` | 0.0% | Binge drinking among adults (Health Risk Behaviors, crude prevalence %) (source field `binge_pct`). |
| `bphigh_pct` | `DOUBLE` | 0.0% | High blood pressure among adults (Health Outcomes, crude prevalence %) (source field `bphigh_pct`). |
| `bpmed_pct` | `DOUBLE` | 0.0% | Taking medicine to control high blood pressure among adults with high blood pressure (Prevention, crude prevalence %) (source field `bpmed_pct`). |
| `cancer_pct` | `DOUBLE` | 0.0% | Cancer (non-skin) or melanoma among adults (Health Outcomes, crude prevalence %) (source field `cancer_pct`). |
| `casthma_pct` | `DOUBLE` | 0.0% | Current asthma among adults (Health Outcomes, crude prevalence %) (source field `casthma_pct`). |
| `chd_pct` | `DOUBLE` | 0.0% | Coronary heart disease among adults (Health Outcomes, crude prevalence %) (source field `chd_pct`). |
| `checkup_pct` | `DOUBLE` | 0.0% | Visits to doctor for routine checkup within the past year among adults (Prevention, crude prevalence %) (source field `checkup_pct`). |
| `cholscreen_pct` | `DOUBLE` | 0.0% | Cholesterol screening among adults (Prevention, crude prevalence %) (source field `cholscreen_pct`). |
| `cognition_pct` | `DOUBLE` | 0.0% | Cognitive disability among adults (Disability, crude prevalence %) (source field `cognition_pct`). |
| `colon_screen_pct` | `DOUBLE` | 0.0% | Colorectal cancer screening among adults aged 45–75 years (Prevention, crude prevalence %) (source field `colon_screen_pct`). |
| `copd_pct` | `DOUBLE` | 0.0% | Chronic obstructive pulmonary disease among adults (Health Outcomes, crude prevalence %) (source field `copd_pct`). |
| `csmoking_pct` | `DOUBLE` | 0.0% | Current cigarette smoking among adults (Health Risk Behaviors, crude prevalence %) (source field `csmoking_pct`). |
| `dental_pct` | `DOUBLE` | 0.0% | Visited dentist or dental clinic in the past year among adults (Prevention, crude prevalence %) (source field `dental_pct`). |
| `depression_pct` | `DOUBLE` | 0.0% | Depression among adults (Health Outcomes, crude prevalence %) (source field `depression_pct`). |
| `diabetes_pct` | `DOUBLE` | 0.0% | Diagnosed diabetes among adults (Health Outcomes, crude prevalence %) (source field `diabetes_pct`). |
| `disability_pct` | `DOUBLE` | 0.0% | Any disability among adults (Disability, crude prevalence %) (source field `disability_pct`). |
| `ghlth_pct` | `DOUBLE` | 0.0% | Fair or poor self-rated health status among adults (Health Status, crude prevalence %) (source field `ghlth_pct`). |
| `hearing_pct` | `DOUBLE` | 0.0% | Hearing disability among adults (Disability, crude prevalence %) (source field `hearing_pct`). |
| `highchol_pct` | `DOUBLE` | 0.0% | High cholesterol among adults who have ever been screened (Health Outcomes, crude prevalence %) (source field `highchol_pct`). |
| `indeplive_pct` | `DOUBLE` | 0.0% | Independent living disability among adults (Disability, crude prevalence %) (source field `indeplive_pct`). |
| `lpa_pct` | `DOUBLE` | 0.0% | No leisure-time physical activity among adults (Health Risk Behaviors, crude prevalence %) (source field `lpa_pct`). |
| `mammouse_pct` | `DOUBLE` | 0.0% | Mammography use among women aged 50-74 years (Prevention, crude prevalence %) (source field `mammouse_pct`). |
| `mhlth_pct` | `DOUBLE` | 0.0% | Frequent mental distress among adults (Health Status, crude prevalence %) (source field `mhlth_pct`). |
| `mobility_pct` | `DOUBLE` | 0.0% | Mobility disability among adults (Disability, crude prevalence %) (source field `mobility_pct`). |
| `obesity_pct` | `DOUBLE` | 0.0% | Obesity among adults (Health Outcomes, crude prevalence %) (source field `obesity_pct`). |
| `phlth_pct` | `DOUBLE` | 0.0% | Frequent physical distress among adults (Health Status, crude prevalence %) (source field `phlth_pct`). |
| `selfcare_pct` | `DOUBLE` | 0.0% | Self-care disability among adults (Disability, crude prevalence %) (source field `selfcare_pct`). |
| `sleep_pct` | `DOUBLE` | 0.0% | Short sleep duration among adults (Health Risk Behaviors, crude prevalence %) (source field `sleep_pct`). |
| `stroke_pct` | `DOUBLE` | 0.0% | Stroke among adults (Health Outcomes, crude prevalence %) (source field `stroke_pct`). |
| `teethlost_pct` | `DOUBLE` | 0.0% | All teeth lost among adults aged >=65 years (Health Outcomes, crude prevalence %) (source field `teethlost_pct`). |
| `vision_pct` | `DOUBLE` | 0.0% | Vision disability among adults (Disability, crude prevalence %) (source field `vision_pct`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Dropped the misleading per-tract `year` pivot artifact (CDC PLACES 2025 release mixes 2023 annual BRFSS measures with 2022 biennial measures such as dental visits, teeth lost, and cholesterol screening by *measure*, not by tract).
- Covers 119 of 122 Cameron County 2020 Census tracts (excludes only zero-population special tracts `48061980001`, `48061980100` and open-water tract `48061990000`).

## License & Provenance

- **Producer:** US Centers for Disease Control and Prevention (CDC)
- **Upstream source:** [https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh](https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-Census-Tract-D/cwsq-ngmh)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
