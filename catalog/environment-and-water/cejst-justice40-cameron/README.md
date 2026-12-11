# CEQ Climate & Economic Justice Screening Tool (CEJST / Justice40) Tracts (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/cejst-justice40-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

White House Council on Environmental Quality (CEQ) Climate and Economic Justice Screening Tool (CEJST / Justice40) tract-level burden indicators for Cameron County, Texas (86 Census 2010 tracts; 79 tracts / 91.9% designated federally disadvantaged across climate, energy, health, housing, legacy pollution, transportation, water, and workforce criteria).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/cejst-justice40-cameron/cejst-justice40-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `INTEGER` | 0.0% | ObjectID (source field `FID`). |
| `GEOID10` | `VARCHAR` | 0.0% | 2010 FIPS Code (source field `GEOID10`). |
| `SF` | `VARCHAR` | 0.0% | State/Territory (source field `SF`). |
| `CF` | `VARCHAR` | 0.0% | County Name (source field `CF`). |
| `DF_PFS` | `DOUBLE` | 0.0% | Diagnosed diabetes among adults aged greater than or equal to 18 years (percentile) (source field `DF_PFS`). |
| `AF_PFS` | `DOUBLE` | 0.0% | Current asthma among adults aged greater than or equal to 18 years (percentile) (source field `AF_PFS`). |
| `HDF_PFS` | `DOUBLE` | 0.0% | Coronary heart disease among adults aged greater than or equal to 18 years (percentile) (source field `HDF_PFS`). |
| `DSF_PFS` | `DOUBLE` | 0.0% | Diesel particulate matter exposure (percentile) (source field `DSF_PFS`). |
| `EBF_PFS` | `DOUBLE` | 0.0% | Energy burden (percentile) (source field `EBF_PFS`). |
| `EALR_PFS` | `DOUBLE` | 0.0% | Expected agricultural loss rate (Natural Hazards Risk Index) (percentile) (source field `EALR_PFS`). |
| `EBLR_PFS` | `DOUBLE` | 0.0% | Expected building loss rate (Natural Hazards Risk Index) (percentile) (source field `EBLR_PFS`). |
| `EPLR_PFS` | `DOUBLE` | 0.0% | Expected population loss rate (Natural Hazards Risk Index) (percentile) (source field `EPLR_PFS`). |
| `HBF_PFS` | `DOUBLE` | 0.0% | Housing burden (percent) (percentile) (source field `HBF_PFS`). |
| `LLEF_PFS` | `DOUBLE` | 0.0% | Low life expectancy (percentile) (source field `LLEF_PFS`). |
| `LIF_PFS` | `DOUBLE` | 0.0% | Linguistic isolation (percent) (percentile) (source field `LIF_PFS`). |
| `LMI_PFS` | `DOUBLE` | 0.0% | Low median household income as a percent of area median income (percentile) (source field `LMI_PFS`). |
| `PM25F_PFS` | `DOUBLE` | 0.0% | PM2.5 in the air (percentile) (source field `PM25F_PFS`). |
| `HSEF` | `DOUBLE` | 0.0% | Percent individuals age 25 or over with less than high school degree (source field `HSEF`). |
| `P100_PFS` | `DOUBLE` | 0.0% | Percent of individuals < 100% Federal Poverty Line (percentile) (source field `P100_PFS`). |
| `P200_I_PFS` | `DOUBLE` | 0.0% | Percent of individuals below 200% Federal Poverty Line (percentile) (source field `P200_I_PFS`). |
| `AJDLI_ET` | `INTEGER` | 0.0% | Meets the less stringent low income criterion for the adjacency index? (source field `AJDLI_ET`). |
| `LPF_PFS` | `DOUBLE` | 0.0% | Percent pre-1960s housing (lead paint indicator) (percentile) (source field `LPF_PFS`). |
| `KP_PFS` | `DOUBLE` | 0.0% | Share of homes with no kitchen or indoor plumbing (percent) (percentile) (source field `KP_PFS`). |
| `NPL_PFS` | `DOUBLE` | 0.0% | Proximity to NPL sites (percentile) (source field `NPL_PFS`). |
| `RMP_PFS` | `DOUBLE` | 0.0% | Proximity to Risk Management Plan (RMP) facilities (percentile) (source field `RMP_PFS`). |
| `TSDF_PFS` | `DOUBLE` | 0.0% | Proximity to hazardous waste sites (percentile) (source field `TSDF_PFS`). |
| `TPF` | `INTEGER` | 0.0% | Total population (source field `TPF`). |
| `TF_PFS` | `DOUBLE` | 0.0% | Traffic proximity and volume (percentile) (source field `TF_PFS`). |
| `UF_PFS` | `DOUBLE` | 0.0% | Unemployment (percent) (percentile) (source field `UF_PFS`). |
| `WF_PFS` | `DOUBLE` | 0.0% | Wastewater discharge (percentile) (source field `WF_PFS`). |
| `UST_PFS` | `DOUBLE` | 0.0% | Leaky underground storage tanks (percentile) (source field `UST_PFS`). |
| `N_WTR` | `INTEGER` | 0.0% | Water and Wastewater Disadvantaged (source field `N_WTR`). |
| `N_WKFC` | `INTEGER` | 0.0% | Workforce Development Disadvantaged (source field `N_WKFC`). |
| `N_CLT` | `INTEGER` | 0.0% | Climate Change Disadvantaged (source field `N_CLT`). |
| `N_ENY` | `INTEGER` | 0.0% | Energy Disadvantaged (source field `N_ENY`). |
| `N_TRN` | `INTEGER` | 0.0% | Transportation Disadvantaged (source field `N_TRN`). |
| `N_HSG` | `INTEGER` | 0.0% | Housing Disadvantaged (source field `N_HSG`). |
| `N_PLN` | `INTEGER` | 0.0% | Legacy Pollution Disadvantaged (source field `N_PLN`). |
| `N_HLTH` | `INTEGER` | 0.0% | Health Disadvantaged (source field `N_HLTH`). |
| `SN_C` | `INTEGER` | 0.0% | Identified as disadvantaged (source field `SN_C`). |
| `SN_T` | `VARCHAR` | 0.0% | Identified as disadvantaged due to tribal overlap (source field `SN_T`). |
| `DLI` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for diabetes, is low income, and has a low percent of higher ed students? (source field `DLI`). |
| `ALI` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for asthma, is low income, and has a low percent of higher ed students? (source field `ALI`). |
| `PLHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for households at or below 100% federal poverty level, has low HS attainment, and has a low percent of higher ed students? (source field `PLHSE`). |
| `LMILHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for low median household income as a percent of area median income, has low HS attainment, and has a low percent of higher ed students? (source field `LMILHSE`). |
| `ULHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for unemployment, has low HS attainment, and has a low percent of higher ed students? (source field `ULHSE`). |
| `EPL_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for expected population loss (source field `EPL_ET`). |
| `EAL_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for expected agricultural loss (source field `EAL_ET`). |
| `EBL_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for expected building loss (source field `EBL_ET`). |
| `EB_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for energy burden (source field `EB_ET`). |
| `PM25_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for PM 2.5 exposure (source field `PM25_ET`). |
| `DS_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for diesel particulate matter (source field `DS_ET`). |
| `TP_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for traffic proximity (source field `TP_ET`). |
| `LPP_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for lead paint and the median house value is less than 90th percentile (source field `LPP_ET`). |
| `HRS_ET` | `VARCHAR` | 0.0% | Tract-level redlining score meets or exceeds 3.25 (source field `HRS_ET`). |
| `KP_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for share of homes without indoor plumbing or a kitchen (source field `KP_ET`). |
| `HB_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for housing burden (source field `HB_ET`). |
| `RMP_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for Risk Management Plan (RMP) proximity (source field `RMP_ET`). |
| `NPL_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for NPL (superfund sites) proximity (source field `NPL_ET`). |
| `TSDF_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for proximity to hazardous waste sites (source field `TSDF_ET`). |
| `WD_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for wastewater discharge (source field `WD_ET`). |
| `UST_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for leaky underwater storage tanks (source field `UST_ET`). |
| `DB_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for diabetes (source field `DB_ET`). |
| `A_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for asthma (source field `A_ET`). |
| `HD_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for heart disease (source field `HD_ET`). |
| `LLE_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for low life expectancy (source field `LLE_ET`). |
| `UN_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for unemployment (source field `UN_ET`). |
| `LISO_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for households in linguistic isolation (source field `LISO_ET`). |
| `POV_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for households at or below 100% federal poverty level (source field `POV_ET`). |
| `LMI_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for low median household income as a percent of area median income (source field `LMI_ET`). |
| `IA_LMI_ET` | `INTEGER` | 0.0% | Low median household income as a percent of territory median income in 2009 exceeds 90th percentile (source field `IA_LMI_ET`). |
| `IA_UN_ET` | `INTEGER` | 0.0% | Unemployment (percent) in 2009 exceeds 90th percentile (source field `IA_UN_ET`). |
| `IA_POV_ET` | `INTEGER` | 0.0% | Percentage households below 100% of federal poverty line in 2009 exceeds 90th percentile (source field `IA_POV_ET`). |
| `TC` | `INTEGER` | 0.0% | Total threshold criteria exceeded (source field `TC`). |
| `CC` | `INTEGER` | 0.0% | Total categories exceeded (source field `CC`). |
| `IAULHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for unemployment and has low HS education in 2009 (island areas)? (source field `IAULHSE`). |
| `IAPLHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for households at or below 100% federal poverty level and has low HS education in 2009 (island areas)? (source field `IAPLHSE`). |
| `IALMILHSE` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for low median household income as a percent of area median income and has low HS education in 2009 (island areas)? (source field `IALMILHSE`). |
| `IALMIL_76` | `INTEGER` | 0.0% | Low median household income as a percent of territory median income in 2009 (percentile) (source field `IALMIL_76`). |
| `IAPLHS_77` | `INTEGER` | 0.0% | Percentage households below 100% of federal poverty line in 2009 for island areas (percentile) (source field `IAPLHS_77`). |
| `IAULHS_78` | `INTEGER` | 0.0% | Unemployment (percent) in 2009 for island areas (percentile) (source field `IAULHS_78`). |
| `LHE` | `INTEGER` | 0.0% | Low high school education and low percent of higher ed students (source field `LHE`). |
| `IALHE` | `INTEGER` | 0.0% | Low high school education in 2009 (island areas) (source field `IALHE`). |
| `IAHSEF` | `INTEGER` | 0.0% | Percent individuals age 25 or over with less than high school degree in 2009 (source field `IAHSEF`). |
| `N_CLT_EOMI` | `INTEGER` | 0.0% | At least one climate threshold exceeded (source field `N_CLT_EOMI`). |
| `N_ENY_EOMI` | `INTEGER` | 0.0% | At least one energy threshold exceeded (source field `N_ENY_EOMI`). |
| `N_TRN_EOMI` | `INTEGER` | 0.0% | At least one traffic threshold exceeded (source field `N_TRN_EOMI`). |
| `N_HSG_EOMI` | `INTEGER` | 0.0% | At least one housing threshold exceeded (source field `N_HSG_EOMI`). |
| `N_PLN_EOMI` | `INTEGER` | 0.0% | At least one pollution threshold exceeded (source field `N_PLN_EOMI`). |
| `N_WTR_EOMI` | `INTEGER` | 0.0% | At least one water threshold exceeded (source field `N_WTR_EOMI`). |
| `N_HLTH_88` | `INTEGER` | 0.0% | At least one health threshold exceeded (source field `N_HLTH_88`). |
| `N_WKFC_89` | `INTEGER` | 0.0% | At least one workforce threshold exceeded (source field `N_WKFC_89`). |
| `FPL200S` | `INTEGER` | 0.0% | Exceeds Federal Poverty Level 200 threshold (source field `FPL200S`). |
| `N_WKFC_91` | `INTEGER` | 0.0% | Both workforce socioeconomic indicators exceeded (source field `N_WKFC_91`). |
| `TD_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for DOT travel barriers (source field `TD_ET`). |
| `TD_PFS` | `DOUBLE` | 0.0% | DOT Travel Barriers Score (percentile) (source field `TD_PFS`). |
| `FLD_PFS` | `DOUBLE` | 0.0% | Share of properties at risk of flood in 30 years (percentile) (source field `FLD_PFS`). |
| `WFR_PFS` | `DOUBLE` | 0.0% | Share of properties at risk of fire in 30 years (percentile) (source field `WFR_PFS`). |
| `FLD_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for share of properties at risk of flood in 30 years (source field `FLD_ET`). |
| `WFR_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for share of properties at risk of fire in 30 years (source field `WFR_ET`). |
| `ADJ_ET` | `INTEGER` | 0.0% | Is the tract surrounded by disadvantaged communities? (source field `ADJ_ET`). |
| `IS_PFS` | `DOUBLE` | 0.0% | Share of the tract's land area that is covered by impervious surface or cropland as a percent (percentile) (source field `IS_PFS`). |
| `IS_ET` | `INTEGER` | 0.0% | Greater than or equal to the 90th percentile for share of the tract's land area that is covered by impervious surface or cropland as a percent and is low income? (source field `IS_ET`). |
| `AML_ET` | `INTEGER` | 0.0% | Is there at least one abandoned mine in this census tract, where missing data is treated as False? (source field `AML_ET`). |
| `FUDS_RAW` | `VARCHAR` | 0.0% | Is there at least one Formerly Used Defense Site (FUDS) in the tract? (source field `FUDS_RAW`). |
| `FUDS_ET` | `INTEGER` | 0.0% | Is there at least one Formerly Used Defense Site (FUDS) in the tract, where missing data is treated as False? (source field `FUDS_ET`). |
| `IMP_FLG` | `VARCHAR` | 0.0% | Income data has been estimated (imputed) based on neighbor income (source field `IMP_FLG`). |
| `DM_B` | `DOUBLE` | 0.0% | Percent Black or African American (source field `DM_B`). |
| `DM_AI` | `DOUBLE` | 0.0% | Percent American Indian / Alaska Native (source field `DM_AI`). |
| `DM_A` | `DOUBLE` | 0.0% | Percent Asian (source field `DM_A`). |
| `DM_HI` | `INTEGER` | 0.0% | Percent Native Hawaiian or Pacific (source field `DM_HI`). |
| `DM_T` | `DOUBLE` | 0.0% | Percent two or more races (source field `DM_T`). |
| `DM_W` | `DOUBLE` | 0.0% | Percent White (source field `DM_W`). |
| `DM_H` | `DOUBLE` | 0.0% | Percent Hispanic or Latino (source field `DM_H`). |
| `DM_O` | `DOUBLE` | 0.0% | Percent other races (source field `DM_O`). |
| `AGE_10` | `DOUBLE` | 0.0% | Percent age under 10 (source field `AGE_10`). |
| `AGE_MIDDLE` | `DOUBLE` | 0.0% | Percent age 10 to 64 (source field `AGE_MIDDLE`). |
| `AGE_OLD` | `DOUBLE` | 0.0% | Percent age over 64 (source field `AGE_OLD`). |
| `TA_COU_116` | `INTEGER` | 0.0% | Number of Tribal areas within Census tract for Alaska (source field `TA_COU_116`). |
| `TA_COUNT_C` | `INTEGER` | 0.0% | Number of Tribal areas within Census tract (source field `TA_COUNT_C`). |
| `TA_PERC` | `INTEGER` | 0.0% | Percent of the Census tract that is within Tribal areas (source field `TA_PERC`). |
| `TA_PERC_FE` | `INTEGER` | 0.0% | Percent of the Census tract that is within Tribal areas, for display (source field `TA_PERC_FE`). |
| `UI_EXP` | `VARCHAR` | 0.0% | Methodology type used (source field `UI_EXP`). |
| `THRHLD` | `INTEGER` | 0.0% | Total thresholds possible (source field `THRHLD`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Shape Area (source field `Shape__Area`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Length`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** White House Council on Environmental Quality (CEQ)
- **Upstream source:** [https://screeningtool.geoplatform.gov/](https://screeningtool.geoplatform.gov/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Census Tract Vintage & Join Notes

- **2010 Census tract vintage (`GEOID10`):** CEJST v1.0 uses **2010 Census tract boundaries (86 tracts in Cameron County)**, whereas `census-tiger-cameron-tracts`, `census-acs5-cameron-2024`, and `cdc-places-cameron-2025` use **2020 Census tracts (122 tracts)**. Only 60 of 86 `GEOID10` codes match 2020 `GEOID` directly; use a spatial overlap join (`ST_Intersects`) or the Census 2010-to-2020 tract relationship crosswalk when joining to 2020-vintage datasets.
- **Empty string normalization:** Converted 100%-blank whitespace values in `SN_T` and `HRS_ET` to `NULL`.
