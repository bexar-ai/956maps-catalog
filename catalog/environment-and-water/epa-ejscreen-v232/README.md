# EPA EJScreen v2.32 Environmental Justice Indicators by Block Group (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/epa-ejscreen-v232/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

EPA EJScreen v2.32 U.S. percentile environmental justice and demographic screening indicators strictly for Cameron County Census block groups (`ID LIKE '48061%'`), covering PM2.5, ozone, diesel PM, hazardous waste/Superfund/RMP proximity, wastewater discharge, low-income share, and linguistic isolation.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-v232/epa-ejscreen-v232.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Unique ID for block group in geodatabase (source field `OBJECTID`). |
| `ID` | `VARCHAR` | 0.0% | Census FIPS code for block group (source field `ID`). |
| `STATE_NAME` | `VARCHAR` | 0.0% | Name of state (source field `STATE_NAME`). |
| `ST_ABBREV` | `VARCHAR` | 0.0% | Two-letter abbreviation for state (source field `ST_ABBREV`). |
| `CNTY_NAME` | `VARCHAR` | 0.0% | County Name (source field `CNTY_NAME`). |
| `REGION` | `BIGINT` | 0.0% | US EPA region number (source field `REGION`). |
| `ACSTOTPOP` | `BIGINT` | 0.0% | Total population (source field `ACSTOTPOP`). |
| `ACSIPOVBAS` | `BIGINT` | 0.0% | Population for whom poverty status is determined (source field `ACSIPOVBAS`). |
| `ACSEDUCBAS` | `BIGINT` | 0.0% | Population 25 years and over (source field `ACSEDUCBAS`). |
| `ACSTOTHH` | `BIGINT` | 0.0% | Households (for limited English speaking) (source field `ACSTOTHH`). |
| `ACSTOTHU` | `BIGINT` | 0.0% | Housing units (for % built pre-1960) (source field `ACSTOTHU`). |
| `ACSUNEMPBAS` | `BIGINT` | 0.0% | Unemployment base--persons in civilian labor force (unemployment rate) (source field `ACSUNEMPBAS`). |
| `ACSDISABBAS` | `BIGINT` | 0.0% | Disability base--civilian non-institutionalized population (source field `ACSDISABBAS`). |
| `DEMOGIDX_2` | `DOUBLE` | 0.0% | Demographic Index  (source field `DEMOGIDX_2`). |
| `DEMOGIDX_5` | `DOUBLE` | 0.0% | Supplemental Demographic Index (source field `DEMOGIDX_5`). |
| `PEOPCOLOR` | `BIGINT` | 0.0% | People of color (source field `PEOPCOLOR`). |
| `PEOPCOLORPCT` | `DOUBLE` | 0.0% | % people of color (source field `PEOPCOLORPCT`). |
| `LOWINCOME` | `BIGINT` | 0.0% | Low income (source field `LOWINCOME`). |
| `LOWINCPCT` | `DOUBLE` | 0.0% | % low income (source field `LOWINCPCT`). |
| `UNEMPLOYED` | `BIGINT` | 0.0% | Unemployed in civilian labor force (source field `UNEMPLOYED`). |
| `UNEMPPCT` | `DOUBLE` | 0.31% | % unemployed (source field `UNEMPPCT`). |
| `DISABILITY` | `BIGINT` | 0.0% | Persons with disabilities (source field `DISABILITY`). |
| `DISABILITYPCT` | `DOUBLE` | 0.0% | % persons with disabilities (source field `DISABILITYPCT`). |
| `LINGISO` | `BIGINT` | 0.0% | Limited English speaking households (source field `LINGISO`). |
| `LINGISOPCT` | `DOUBLE` | 0.0% | % Limited English speaking households (source field `LINGISOPCT`). |
| `LESSHS` | `BIGINT` | 0.0% | Less than high school education (source field `LESSHS`). |
| `LESSHSPCT` | `DOUBLE` | 0.0% | % less than high school education (source field `LESSHSPCT`). |
| `UNDER5` | `BIGINT` | 0.0% | Under age 5 (source field `UNDER5`). |
| `UNDER5PCT` | `DOUBLE` | 0.0% | % under age 5 (source field `UNDER5PCT`). |
| `OVER64` | `BIGINT` | 0.0% | Over age 64 (source field `OVER64`). |
| `OVER64PCT` | `DOUBLE` | 0.0% | % over age 64 (source field `OVER64PCT`). |
| `LIFEEXPPCT` | `DOUBLE` | 1.53% | % low life expectancy (source field `LIFEEXPPCT`). |
| `PM25` | `DOUBLE` | 0.0% | Particulate Matter 2.5 (source field `PM25`). |
| `OZONE` | `DOUBLE` | 0.0% | Ozone (source field `OZONE`). |
| `DSLPM` | `DOUBLE` | 0.61% | Diesel particulate matter (source field `DSLPM`). |
| `RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air (source field `RSEI_AIR`). |
| `PTRAF` | `DOUBLE` | 0.61% | Traffic proximity (source field `PTRAF`). |
| `PRE1960` | `BIGINT` | 0.0% | Housing units built before 1960 (source field `PRE1960`). |
| `PRE1960PCT` | `DOUBLE` | 0.0% | Lead Paint (source field `PRE1960PCT`). |
| `PNPL` | `DOUBLE` | 0.61% | Superfund proximity (source field `PNPL`). |
| `PRMP` | `DOUBLE` | 0.61% | RMP facility proximity (source field `PRMP`). |
| `PTSDF` | `DOUBLE` | 0.61% | Hazardous waste proximity (source field `PTSDF`). |
| `UST` | `DOUBLE` | 0.31% | Underground storage tanks (source field `UST`). |
| `PWDIS` | `DOUBLE` | 0.61% | Wastewater discharge (source field `PWDIS`). |
| `NO2` | `DOUBLE` | 0.31% | Nitrogen Dioxide (NO2) (source field `NO2`). |
| `DWATER` | `DOUBLE` | 1.22% | Drinking Water Non-Compliance (source field `DWATER`). |
| `D2_PM25` | `DOUBLE` | 0.0% | Particulate Matter 2.5 EJ Index (source field `D2_PM25`). |
| `D5_PM25` | `DOUBLE` | 0.0% | Particulate Matter 2.5 Supplemental Index (source field `D5_PM25`). |
| `D2_OZONE` | `DOUBLE` | 0.0% | Ozone EJ Index (source field `D2_OZONE`). |
| `D5_OZONE` | `DOUBLE` | 0.0% | Ozone Supplemental Index (source field `D5_OZONE`). |
| `D2_DSLPM` | `DOUBLE` | 0.61% | Diesel particulate matter EJ Index (source field `D2_DSLPM`). |
| `D5_DSLPM` | `DOUBLE` | 0.61% | Diesel particulate matter Supplemental Index (source field `D5_DSLPM`). |
| `D2_RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air EJ Index (source field `D2_RSEI_AIR`). |
| `D5_RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air Supplemental Index (source field `D5_RSEI_AIR`). |
| `D2_PTRAF` | `DOUBLE` | 0.61% | Traffic proximity EJ Index (source field `D2_PTRAF`). |
| `D5_PTRAF` | `DOUBLE` | 0.61% | Traffic proximity Supplemental Index (source field `D5_PTRAF`). |
| `D2_LDPNT` | `DOUBLE` | 0.0% | Lead paint EJ Index (source field `D2_LDPNT`). |
| `D5_LDPNT` | `DOUBLE` | 0.0% | Lead paint Supplemental Index (source field `D5_LDPNT`). |
| `D2_PNPL` | `DOUBLE` | 0.61% | Superfund Proximity EJ Index (source field `D2_PNPL`). |
| `D5_PNPL` | `DOUBLE` | 0.61% | Superfund Proximity Supplemental Index (source field `D5_PNPL`). |
| `D2_PRMP` | `DOUBLE` | 0.61% | RMP Facility Proximity EJ Index (source field `D2_PRMP`). |
| `D5_PRMP` | `DOUBLE` | 0.61% | RMP Facility Proximity Supplemental Index (source field `D5_PRMP`). |
| `D2_PTSDF` | `DOUBLE` | 0.61% | Hazardous waste proximity EJ Index (source field `D2_PTSDF`). |
| `D5_PTSDF` | `DOUBLE` | 0.61% | Hazardous waste proximity Supplemental Index (source field `D5_PTSDF`). |
| `D2_UST` | `DOUBLE` | 0.31% | Underground storage tanks EJ Index (source field `D2_UST`). |
| `D5_UST` | `DOUBLE` | 0.31% | Underground storage tanks Supplemental Index (source field `D5_UST`). |
| `D2_PWDIS` | `DOUBLE` | 0.61% | Wastewater discharge EJ Index (source field `D2_PWDIS`). |
| `D5_PWDIS` | `DOUBLE` | 0.61% | Wastewater discharge Supplemental Index (source field `D5_PWDIS`). |
| `D2_NO2` | `DOUBLE` | 0.31% | Nitrogen Dioxide (NO2) EJ Index (source field `D2_NO2`). |
| `D5_NO2` | `DOUBLE` | 0.31% | Nitrogen Dioxide (NO2) Supplemental Index (source field `D5_NO2`). |
| `D2_DWATER` | `DOUBLE` | 1.22% | Drinking Water Non-Compliance EJ Index (source field `D2_DWATER`). |
| `D5_DWATER` | `DOUBLE` | 1.22% | Drinking Water Non-Compliance Supplemental Index (source field `D5_DWATER`). |
| `P_DEMOGIDX_2` | `BIGINT` | 0.0% | Percentile for Demographic Index (source field `P_DEMOGIDX_2`). |
| `P_DEMOGIDX_5` | `BIGINT` | 0.0% | Percentile for Supplemental Demographic Index (source field `P_DEMOGIDX_5`). |
| `P_PEOPCOLORPCT` | `BIGINT` | 0.0% | Percentile for % people of color (source field `P_PEOPCOLORPCT`). |
| `P_LOWINCPCT` | `BIGINT` | 0.0% | Percentile for % low income (source field `P_LOWINCPCT`). |
| `P_UNEMPPCT` | `DOUBLE` | 0.31% | Percentile for % unemployed (source field `P_UNEMPPCT`). |
| `P_DISABILITYPCT` | `BIGINT` | 0.0% | Percentile for % persons with disabilities (source field `P_DISABILITYPCT`). |
| `P_LINGISOPCT` | `BIGINT` | 0.0% | Percentile for % limited English speaking (source field `P_LINGISOPCT`). |
| `P_LESSHSPCT` | `BIGINT` | 0.0% | Percentile for % less than high school education (source field `P_LESSHSPCT`). |
| `P_UNDER5PCT` | `BIGINT` | 0.0% | Percentile for % under age 5 (source field `P_UNDER5PCT`). |
| `P_OVER64PCT` | `BIGINT` | 0.0% | Percentile for % over age 64 (source field `P_OVER64PCT`). |
| `P_LIFEEXPPCT` | `DOUBLE` | 1.53% | Percentile for Low Life Expectancy (source field `P_LIFEEXPPCT`). |
| `P_PM25` | `BIGINT` | 0.0% | Percentile for Particulate Matter 2.5 (source field `P_PM25`). |
| `P_OZONE` | `BIGINT` | 0.0% | Percentile for Ozone (source field `P_OZONE`). |
| `P_DSLPM` | `DOUBLE` | 0.61% | Percentile for  Diesel particulate matter (source field `P_DSLPM`). |
| `P_RSEI_AIR` | `DOUBLE` | 0.31% | Percentile for Toxic Releases to Air (source field `P_RSEI_AIR`). |
| `P_PTRAF` | `DOUBLE` | 0.61% | Percentile for Traffic proximity (source field `P_PTRAF`). |
| `P_LDPNT` | `BIGINT` | 0.0% | Percentile for Lead paint (source field `P_LDPNT`). |
| `P_PNPL` | `DOUBLE` | 0.61% | Percentile for Superfund proximity (source field `P_PNPL`). |
| `P_PRMP` | `DOUBLE` | 0.61% | Percentile for RMP facility proximity (source field `P_PRMP`). |
| `P_PTSDF` | `DOUBLE` | 0.61% | Percentile for Hazardous waste proximity (source field `P_PTSDF`). |
| `P_UST` | `DOUBLE` | 0.31% | Percentile for Underground storage tanks (source field `P_UST`). |
| `P_PWDIS` | `DOUBLE` | 0.61% | Percentile for Wastewater discharge (source field `P_PWDIS`). |
| `P_NO2` | `DOUBLE` | 0.31% | Percentile for Nitrogen Dioxide (NO2) (source field `P_NO2`). |
| `P_DWATER` | `DOUBLE` | 1.22% | Percentile for Drinking Water Non-Compliance (source field `P_DWATER`). |
| `P_D2_PM25` | `BIGINT` | 0.0% | Percentile for Particulate Matter 2.5 EJ Index (source field `P_D2_PM25`). |
| `P_D5_PM25` | `BIGINT` | 0.0% | Percentile for Particulate Matter 2.5 Supplemental Index (source field `P_D5_PM25`). |
| `P_D2_OZONE` | `BIGINT` | 0.0% | Percentile for Ozone EJ Index (source field `P_D2_OZONE`). |
| `P_D5_OZONE` | `BIGINT` | 0.0% | Percentile for Ozone Supplemental Index (source field `P_D5_OZONE`). |
| `P_D2_DSLPM` | `DOUBLE` | 0.61% | Percentile for Diesel particulate matter EJ Index (source field `P_D2_DSLPM`). |
| `P_D5_DSLPM` | `DOUBLE` | 0.61% | Percentile for Diesel particulate matter Supplemental Index (source field `P_D5_DSLPM`). |
| `P_D2_RSEI_AIR` | `DOUBLE` | 0.31% | Percentile for Toxic Releases to Air EJ Index (source field `P_D2_RSEI_AIR`). |
| `P_D5_RSEI_AIR` | `DOUBLE` | 0.31% | Percentile for Toxic Releases to Air Supplemental Index (source field `P_D5_RSEI_AIR`). |
| `P_D2_PTRAF` | `DOUBLE` | 0.61% | Percentile for Traffic proximity EJ Index (source field `P_D2_PTRAF`). |
| `P_D5_PTRAF` | `DOUBLE` | 0.61% | Percentile for Traffic proximity Supplemental Index (source field `P_D5_PTRAF`). |
| `P_D2_LDPNT` | `BIGINT` | 0.0% | Percentile for Lead paint EJ Index (source field `P_D2_LDPNT`). |
| `P_D5_LDPNT` | `BIGINT` | 0.0% | Percentile for Lead paint Supplemental Index (source field `P_D5_LDPNT`). |
| `P_D2_PNPL` | `DOUBLE` | 0.61% | Percentile for Superfund proximity EJ Index (source field `P_D2_PNPL`). |
| `P_D5_PNPL` | `DOUBLE` | 0.61% | Percentile for Superfund proximity Supplemental Index (source field `P_D5_PNPL`). |
| `P_D2_PRMP` | `DOUBLE` | 0.61% | Percentile for RMP Facility Proximity EJ Index (source field `P_D2_PRMP`). |
| `P_D5_PRMP` | `DOUBLE` | 0.61% | Percentile for RMP Facility Proximity Supplemental Index (source field `P_D5_PRMP`). |
| `P_D2_PTSDF` | `DOUBLE` | 0.61% | Percentile for Hazardous waste proximity EJ Index (source field `P_D2_PTSDF`). |
| `P_D5_PTSDF` | `DOUBLE` | 0.61% | Percentile for Hazardous waste proximity Supplemental Index (source field `P_D5_PTSDF`). |
| `P_D2_UST` | `DOUBLE` | 0.31% | Percentile for Underground storage tanks EJ Index (source field `P_D2_UST`). |
| `P_D5_UST` | `DOUBLE` | 0.31% | Percentile for Underground storage tanks Supplemental Index (source field `P_D5_UST`). |
| `P_D2_PWDIS` | `DOUBLE` | 0.61% | Percentile for Wastewater discharge EJ Index (source field `P_D2_PWDIS`). |
| `P_D5_PWDIS` | `DOUBLE` | 0.61% | Percentile for Wastewater discharge Supplemental Index (source field `P_D5_PWDIS`). |
| `P_D2_NO2` | `DOUBLE` | 0.31% | Percentile for Nitrogen Dioxide (NO2) EJ Index (source field `P_D2_NO2`). |
| `P_D5_NO2` | `DOUBLE` | 0.31% | Percentile for Nitrogen Dioxide (NO2) Supplemental Index (source field `P_D5_NO2`). |
| `P_D2_DWATER` | `DOUBLE` | 1.22% | Percentile for Drinking Water Non-Compliance EJ Index (source field `P_D2_DWATER`). |
| `P_D5_DWATER` | `DOUBLE` | 1.22% | Percentile for Drinking Water Non-Compliance Supplemental Index (source field `P_D5_DWATER`). |
| `B_DEMOGIDX_2` | `BIGINT` | 0.0% | Map color bin for Demographic Index (source field `B_DEMOGIDX_2`). |
| `B_DEMOGIDX_5` | `BIGINT` | 0.0% | Map color bin for Supplemental Demographic Index (source field `B_DEMOGIDX_5`). |
| `B_PEOPCOLORPCT` | `BIGINT` | 0.0% | Map color bin for % people of color (source field `B_PEOPCOLORPCT`). |
| `B_LOWINCPCT` | `BIGINT` | 0.0% | Map color bin for % low income (source field `B_LOWINCPCT`). |
| `B_UNEMPPCT` | `DOUBLE` | 0.31% | Map color bin for % unemployed (source field `B_UNEMPPCT`). |
| `B_DISABILITYPCT` | `BIGINT` | 0.0% | Map color bin for % persons with disabilities (source field `B_DISABILITYPCT`). |
| `B_LINGISOPCT` | `BIGINT` | 0.0% | Map color bin for % limited English speaking (source field `B_LINGISOPCT`). |
| `B_LESSHSPCT` | `BIGINT` | 0.0% | Map color bin for % less than high school education (source field `B_LESSHSPCT`). |
| `B_UNDER5PCT` | `BIGINT` | 0.0% | Map color bin for % under age 5 (source field `B_UNDER5PCT`). |
| `B_OVER64PCT` | `BIGINT` | 0.0% | Map color bin for % over age 64 (source field `B_OVER64PCT`). |
| `B_LIFEEXPPCT` | `DOUBLE` | 1.53% | Map color bin for Low Life Expectancy (source field `B_LIFEEXPPCT`). |
| `B_PM25` | `BIGINT` | 0.0% | Map color bin for Particulate Matter 2.5 (source field `B_PM25`). |
| `B_OZONE` | `BIGINT` | 0.0% | Map color bin for Ozone (source field `B_OZONE`). |
| `B_DSLPM` | `DOUBLE` | 0.61% | Map color bin for  Diesel particulate matter (source field `B_DSLPM`). |
| `B_RSEI_AIR` | `DOUBLE` | 0.31% | Map color bin for Toxic Releases to Air (source field `B_RSEI_AIR`). |
| `B_PTRAF` | `DOUBLE` | 0.61% | Map color bin for Traffic proximity (source field `B_PTRAF`). |
| `B_LDPNT` | `BIGINT` | 0.0% | Map color bin for Lead paint (source field `B_LDPNT`). |
| `B_PNPL` | `DOUBLE` | 0.61% | Map color bin for Superfund proximity (source field `B_PNPL`). |
| `B_PRMP` | `DOUBLE` | 0.61% | Map color bin for RMP facility proximity (source field `B_PRMP`). |
| `B_PTSDF` | `DOUBLE` | 0.61% | Map color bin for Hazardous waste proximity (source field `B_PTSDF`). |
| `B_UST` | `DOUBLE` | 0.31% | Map color bin for Underground storage tanks (source field `B_UST`). |
| `B_PWDIS` | `DOUBLE` | 0.61% | Map color bin for Wastewater discharge (source field `B_PWDIS`). |
| `B_NO2` | `DOUBLE` | 0.31% | Map color bin for Nitrogen Dioxide (NO2) (source field `B_NO2`). |
| `B_DWATER` | `DOUBLE` | 1.22% | Map color bin for Drinking Water Non-Compliance (source field `B_DWATER`). |
| `B_D2_PM25` | `BIGINT` | 0.0% | Map color bin for Particulate Matter 2.5 EJ Index (source field `B_D2_PM25`). |
| `B_D5_PM25` | `BIGINT` | 0.0% | Map color bin for Particulate Matter 2.5 Supplemental Index (source field `B_D5_PM25`). |
| `B_D2_OZONE` | `BIGINT` | 0.0% | Map color bin for Ozone EJ Index (source field `B_D2_OZONE`). |
| `B_D5_OZONE` | `BIGINT` | 0.0% | Map color bin for Ozone Supplemental Index (source field `B_D5_OZONE`). |
| `B_D2_DSLPM` | `DOUBLE` | 0.61% | Map color bin for  Diesel particulate matter EJ Index (source field `B_D2_DSLPM`). |
| `B_D5_DSLPM` | `DOUBLE` | 0.61% | Map color bin for  Diesel particulate matter Supplemental Index (source field `B_D5_DSLPM`). |
| `B_D2_RSEI_AIR` | `DOUBLE` | 0.31% | Map color bin for Toxic Releases to Air EJ Index (source field `B_D2_RSEI_AIR`). |
| `B_D5_RSEI_AIR` | `DOUBLE` | 0.31% | Map color bin for Toxic Releases to Air Supplemental Index (source field `B_D5_RSEI_AIR`). |
| `B_D2_PTRAF` | `DOUBLE` | 0.61% | Map color bin for Traffic proximity EJ Index (source field `B_D2_PTRAF`). |
| `B_D5_PTRAF` | `DOUBLE` | 0.61% | Map color bin for Traffic proximity Supplemental Index (source field `B_D5_PTRAF`). |
| `B_D2_LDPNT` | `BIGINT` | 0.0% | Map color bin for Lead paint EJ Index (source field `B_D2_LDPNT`). |
| `B_D5_LDPNT` | `BIGINT` | 0.0% | Map color bin for Lead paint Supplemental Index (source field `B_D5_LDPNT`). |
| `B_D2_PNPL` | `DOUBLE` | 0.61% | Map color bin for Superfund proximity EJ Index (source field `B_D2_PNPL`). |
| `B_D5_PNPL` | `DOUBLE` | 0.61% | Map color bin for Superfund proximity Supplemental Index (source field `B_D5_PNPL`). |
| `B_D2_PRMP` | `DOUBLE` | 0.61% | Map color bin for RMP Facility Proximity EJ Index (source field `B_D2_PRMP`). |
| `B_D5_PRMP` | `DOUBLE` | 0.61% | Map color bin for RMP Facility Proximity Supplemental Index (source field `B_D5_PRMP`). |
| `B_D2_PTSDF` | `DOUBLE` | 0.61% | Map color bin for Hazardous waste proximity EJ Index (source field `B_D2_PTSDF`). |
| `B_D5_PTSDF` | `DOUBLE` | 0.61% | Map color bin for Hazardous waste proximity Supplemental Index (source field `B_D5_PTSDF`). |
| `B_D2_UST` | `DOUBLE` | 0.31% | Map color bin for Underground storage tanks EJ Index (source field `B_D2_UST`). |
| `B_D5_UST` | `DOUBLE` | 0.31% | Map color bin for Underground storage tanks Supplemental Index (source field `B_D5_UST`). |
| `B_D2_PWDIS` | `DOUBLE` | 0.61% | Map color bin for Wastewater discharge EJ Index (source field `B_D2_PWDIS`). |
| `B_D5_PWDIS` | `DOUBLE` | 0.61% | Map color bin for Wastewater discharge Supplemental Index (source field `B_D5_PWDIS`). |
| `B_D2_NO2` | `DOUBLE` | 0.31% | Map color bin for Nitrogen Dioxide (NO2) EJ Index (source field `B_D2_NO2`). |
| `B_D5_NO2` | `DOUBLE` | 0.31% | Map color bin for Nitrogen Dioxide (NO2) Supplemental Index (source field `B_D5_NO2`). |
| `B_D2_DWATER` | `DOUBLE` | 1.22% | Map color bin for Drinking Water Non-Compliance EJ Index (source field `B_D2_DWATER`). |
| `B_D5_DWATER` | `DOUBLE` | 1.22% | Map color bin for Drinking Water Non-Compliance Supplemental Index (source field `B_D5_DWATER`). |
| `T_DEMOGIDX_2` | `VARCHAR` | 0.0% | Map popup text for Demographic Index (source field `T_DEMOGIDX_2`). |
| `T_DEMOGIDX_5` | `VARCHAR` | 0.0% | Map popup text for Supplemental Demographic Index (source field `T_DEMOGIDX_5`). |
| `T_PEOPCOLORPCT` | `VARCHAR` | 0.0% | Map popup text for % people of color (source field `T_PEOPCOLORPCT`). |
| `T_LOWINCPCT` | `VARCHAR` | 0.0% | Map popup text for % low income (source field `T_LOWINCPCT`). |
| `T_UNEMPPCT` | `VARCHAR` | 0.31% | Map popup text for % unemployed (source field `T_UNEMPPCT`). |
| `T_DISABILITYPCT` | `VARCHAR` | 0.0% | Map popup text for % persons with disabilities (source field `T_DISABILITYPCT`). |
| `T_LINGISOPCT` | `VARCHAR` | 0.0% | Map popup text for % limited English speaking (source field `T_LINGISOPCT`). |
| `T_LESSHSPCT` | `VARCHAR` | 0.0% | Map popup text for % less than high school education (source field `T_LESSHSPCT`). |
| `T_UNDER5PCT` | `VARCHAR` | 0.0% | Map popup text for % under age 5 (source field `T_UNDER5PCT`). |
| `T_OVER64PCT` | `VARCHAR` | 0.0% | Map popup text for % over age 64 (source field `T_OVER64PCT`). |
| `T_LIFEEXPPCT` | `VARCHAR` | 1.53% | Map popup text for Low Life Expectancy (source field `T_LIFEEXPPCT`). |
| `T_PM25` | `VARCHAR` | 0.0% | Map popup text for Particulate Matter 2.5 (source field `T_PM25`). |
| `T_OZONE` | `VARCHAR` | 0.0% | Map popup text for Ozone (source field `T_OZONE`). |
| `T_DSLPM` | `VARCHAR` | 0.61% | Map popup text for  Diesel particulate matter (source field `T_DSLPM`). |
| `T_RSEI_AIR` | `VARCHAR` | 0.31% | Map popup text for Toxic Releases to Air (source field `T_RSEI_AIR`). |
| `T_PTRAF` | `VARCHAR` | 0.61% | Map popup text for Traffic proximity (source field `T_PTRAF`). |
| `T_LDPNT` | `VARCHAR` | 0.0% | Map popup text for Lead paint (source field `T_LDPNT`). |
| `T_PNPL` | `VARCHAR` | 0.61% | Map popup text for Superfund proximity (source field `T_PNPL`). |
| `T_PRMP` | `VARCHAR` | 0.61% | Map popup text for RMP facility proximity (source field `T_PRMP`). |
| `T_PTSDF` | `VARCHAR` | 0.61% | Map popup text for Hazardous waste proximity (source field `T_PTSDF`). |
| `T_UST` | `VARCHAR` | 0.31% | Map popup text for Underground storage tanks (source field `T_UST`). |
| `T_PWDIS` | `VARCHAR` | 0.61% | Map popup text for Wastewater discharge (source field `T_PWDIS`). |
| `T_NO2` | `VARCHAR` | 0.31% | Map popup text for Nitrogen Dioxide (NO2) (source field `T_NO2`). |
| `T_DWATER` | `VARCHAR` | 1.22% | Map popup text for Drinking Water Non-Compliance (source field `T_DWATER`). |
| `T_D2_PM25` | `VARCHAR` | 0.0% | Map popup text for Particulate Matter 2.5 EJ Index (source field `T_D2_PM25`). |
| `T_D5_PM25` | `VARCHAR` | 0.0% | Map popup text for Particulate Matter 2.5 Supplemental Index (source field `T_D5_PM25`). |
| `T_D2_OZONE` | `VARCHAR` | 0.0% | Map popup text for Ozone EJ Index (source field `T_D2_OZONE`). |
| `T_D5_OZONE` | `VARCHAR` | 0.0% | Map popup text for Ozone Supplemental Index (source field `T_D5_OZONE`). |
| `T_D2_DSLPM` | `VARCHAR` | 0.61% | Map popup text for  Diesel particulate matter EJ Index (source field `T_D2_DSLPM`). |
| `T_D5_DSLPM` | `VARCHAR` | 0.61% | Map popup text for  Diesel particulate matter Supplemental Index (source field `T_D5_DSLPM`). |
| `T_D2_RSEI_AIR` | `VARCHAR` | 0.31% | Map popup text for Toxic Releases to Air EJ Index (source field `T_D2_RSEI_AIR`). |
| `T_D5_RSEI_AIR` | `VARCHAR` | 0.31% | Map popup text for Toxic Releases to Air Supplemental Index (source field `T_D5_RSEI_AIR`). |
| `T_D2_PTRAF` | `VARCHAR` | 0.61% | Map popup text for Traffic proximity EJ Index (source field `T_D2_PTRAF`). |
| `T_D5_PTRAF` | `VARCHAR` | 0.61% | Map popup text for Traffic proximity Supplemental Index (source field `T_D5_PTRAF`). |
| `T_D2_LDPNT` | `VARCHAR` | 0.0% | Map popup text for Lead paint EJ Index (source field `T_D2_LDPNT`). |
| `T_D5_LDPNT` | `VARCHAR` | 0.0% | Map popup text for Lead paint Supplemental Index (source field `T_D5_LDPNT`). |
| `T_D2_PNPL` | `VARCHAR` | 0.61% | Map popup text for Superfund proximity EJ Index (source field `T_D2_PNPL`). |
| `T_D5_PNPL` | `VARCHAR` | 0.61% | Map popup text for Superfund proximity Supplemental Index (source field `T_D5_PNPL`). |
| `T_D2_PRMP` | `VARCHAR` | 0.61% | Map popup text for RMP Facility Proximity EJ Index (source field `T_D2_PRMP`). |
| `T_D5_PRMP` | `VARCHAR` | 0.61% | Map popup text for RMP Facility Proximity Supplemental Index (source field `T_D5_PRMP`). |
| `T_D2_PTSDF` | `VARCHAR` | 0.61% | Map popup text for Hazardous waste proximity EJ Index (source field `T_D2_PTSDF`). |
| `T_D5_PTSDF` | `VARCHAR` | 0.61% | Map popup text for Hazardous waste proximity Supplemental Index (source field `T_D5_PTSDF`). |
| `T_D2_UST` | `VARCHAR` | 0.31% | Map popup text for Underground storage tanks EJ Index (source field `T_D2_UST`). |
| `T_D5_UST` | `VARCHAR` | 0.31% | Map popup text for Underground storage tanks Supplemental Index (source field `T_D5_UST`). |
| `T_D2_PWDIS` | `VARCHAR` | 0.61% | Map popup text for Wastewater discharge EJ Index (source field `T_D2_PWDIS`). |
| `T_D5_PWDIS` | `VARCHAR` | 0.61% | Map popup text for Wastewater discharge Supplemental Index (source field `T_D5_PWDIS`). |
| `T_D2_NO2` | `VARCHAR` | 0.31% | Map popup text for Nitrogen Dioxide (NO2) EJ Index (source field `T_D2_NO2`). |
| `T_D5_NO2` | `VARCHAR` | 0.31% | Map popup text for Nitrogen Dioxide (NO2) Supplemental Index (source field `T_D5_NO2`). |
| `T_D2_DWATER` | `VARCHAR` | 1.22% | Map popup text for Drinking Water Non-Compliance EJ Index (source field `T_D2_DWATER`). |
| `T_D5_DWATER` | `VARCHAR` | 1.22% | Map popup text for Drinking Water Non-Compliance Supplemental Index (source field `T_D5_DWATER`). |
| `AREALAND` | `BIGINT` | 0.0% | Land area in square meters (source field `AREALAND`). |
| `AREAWATER` | `BIGINT` | 0.0% | Water area in square meters (source field `AREAWATER`). |
| `NPL_CNT` | `BIGINT` | 0.0% | Number of Superfund facilities in the block group (source field `NPL_CNT`). |
| `TSDF_CNT` | `BIGINT` | 0.0% | Number of Hazardous waste facilities in the block group (source field `TSDF_CNT`). |
| `EXCEED_COUNT_80` | `BIGINT` | 0.0% | EJ Indexes Over 80 Percentile (source field `EXCEED_COUNT_80`). |
| `EXCEED_COUNT_80_SUP` | `BIGINT` | 0.0% | Supplemental Indexes Over 80 Percentile (source field `EXCEED_COUNT_80_SUP`). |
| `DEMOGIDX_2ST` | `DOUBLE` | 0.0% | State Demographic Index (source field `DEMOGIDX_2ST`). |
| `DEMOGIDX_5ST` | `DOUBLE` | 0.0% | State Supplemental Demographic Index (source field `DEMOGIDX_5ST`). |
| `EXCEED_COUNT_90` | `BIGINT` | 0.0% | Source attribute `EXCEED_COUNT_90` (BIGINT; publisher has not released a separate field definition). |
| `EXCEED_COUNT_90_SUP` | `BIGINT` | 0.0% | Source attribute `EXCEED_COUNT_90_SUP` (BIGINT; publisher has not released a separate field definition). |
| `SYMBOLOGY_EXCEED_COUNT_80` | `VARCHAR` | 0.0% | Source attribute `SYMBOLOGY_EXCEED_COUNT_80` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Environmental Protection Agency (EPA EJScreen v2.32)
- **Upstream source:** [https://services2.arcgis.com/w4yiQqB14ZaAGzJq/arcgis/rest/services/EJScreen_US_Percentiles_Block_Group_gdb_V_2.32_(Parent)_view/FeatureServer/0](https://services2.arcgis.com/w4yiQqB14ZaAGzJq/arcgis/rest/services/EJScreen_US_Percentiles_Block_Group_gdb_V_2.32_(Parent)_view/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `327`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
