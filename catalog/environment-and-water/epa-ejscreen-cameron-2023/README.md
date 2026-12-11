# EPA EJScreen Environmental Justice Indicators by Block Group (2023, Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/epa-ejscreen-cameron-2023/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US EPA EJScreen 2023 environmental justice screening indicators and Texas state percentiles across all 327 Census block groups in Cameron County, Texas (PM2.5, ozone, diesel PM, air toxics, traffic proximity, Superfund/RMP/hazardous waste proximity, wastewater discharge, lead paint, and socioeconomic burden).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-cameron-2023/epa-ejscreen-cameron-2023.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Object ID (source field `OBJECTID`). |
| `ID` | `VARCHAR` | 0.0% | Source attribute `ID` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_NAME` | `VARCHAR` | 0.0% | Source attribute `STATE_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `ST_ABBREV` | `VARCHAR` | 0.0% | Source attribute `ST_ABBREV` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_NAME` | `VARCHAR` | 0.0% | Source attribute `CNTY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `REGION` | `INTEGER` | 0.0% | Source attribute `REGION` (INTEGER; publisher has not released a separate field definition). |
| `ACSTOTPOP` | `INTEGER` | 0.0% | Source attribute `ACSTOTPOP` (INTEGER; publisher has not released a separate field definition). |
| `ACSIPOVBAS` | `INTEGER` | 0.0% | Source attribute `ACSIPOVBAS` (INTEGER; publisher has not released a separate field definition). |
| `ACSEDUCBAS` | `INTEGER` | 0.0% | Source attribute `ACSEDUCBAS` (INTEGER; publisher has not released a separate field definition). |
| `ACSTOTHH` | `INTEGER` | 0.0% | Source attribute `ACSTOTHH` (INTEGER; publisher has not released a separate field definition). |
| `ACSTOTHU` | `INTEGER` | 0.0% | Source attribute `ACSTOTHU` (INTEGER; publisher has not released a separate field definition). |
| `ACSUNEMPBAS` | `INTEGER` | 0.0% | Source attribute `ACSUNEMPBAS` (INTEGER; publisher has not released a separate field definition). |
| `DEMOGIDX_2` | `DOUBLE` | 0.0% | Source attribute `DEMOGIDX_2` (DOUBLE; publisher has not released a separate field definition). |
| `DEMOGIDX_5` | `DOUBLE` | 0.0% | Source attribute `DEMOGIDX_5` (DOUBLE; publisher has not released a separate field definition). |
| `PEOPCOLOR` | `INTEGER` | 0.0% | Source attribute `PEOPCOLOR` (INTEGER; publisher has not released a separate field definition). |
| `PEOPCOLORPCT` | `DOUBLE` | 0.0% | Source attribute `PEOPCOLORPCT` (DOUBLE; publisher has not released a separate field definition). |
| `LOWINCOME` | `INTEGER` | 0.0% | Source attribute `LOWINCOME` (INTEGER; publisher has not released a separate field definition). |
| `LOWINCPCT` | `DOUBLE` | 0.0% | Source attribute `LOWINCPCT` (DOUBLE; publisher has not released a separate field definition). |
| `UNEMPLOYED` | `INTEGER` | 0.0% | Source attribute `UNEMPLOYED` (INTEGER; publisher has not released a separate field definition). |
| `UNEMPPCT` | `DOUBLE` | 0.0% | Source attribute `UNEMPPCT` (DOUBLE; publisher has not released a separate field definition). |
| `LINGISO` | `INTEGER` | 0.0% | Source attribute `LINGISO` (INTEGER; publisher has not released a separate field definition). |
| `LINGISOPCT` | `DOUBLE` | 0.0% | Source attribute `LINGISOPCT` (DOUBLE; publisher has not released a separate field definition). |
| `LESSHS` | `INTEGER` | 0.0% | Source attribute `LESSHS` (INTEGER; publisher has not released a separate field definition). |
| `LESSHSPCT` | `DOUBLE` | 0.0% | Source attribute `LESSHSPCT` (DOUBLE; publisher has not released a separate field definition). |
| `UNDER5` | `INTEGER` | 0.0% | Source attribute `UNDER5` (INTEGER; publisher has not released a separate field definition). |
| `UNDER5PCT` | `DOUBLE` | 0.0% | Source attribute `UNDER5PCT` (DOUBLE; publisher has not released a separate field definition). |
| `OVER64` | `INTEGER` | 0.0% | Source attribute `OVER64` (INTEGER; publisher has not released a separate field definition). |
| `OVER64PCT` | `DOUBLE` | 0.0% | Source attribute `OVER64PCT` (DOUBLE; publisher has not released a separate field definition). |
| `LIFEEXPPCT` | `DOUBLE` | 1.53% | Source attribute `LIFEEXPPCT` (DOUBLE; publisher has not released a separate field definition). |
| `PM25` | `DOUBLE` | 0.31% | Source attribute `PM25` (DOUBLE; publisher has not released a separate field definition). |
| `OZONE` | `DOUBLE` | 0.31% | Source attribute `OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `DSLPM` | `DOUBLE` | 0.61% | Source attribute `DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `CANCER` | `DOUBLE` | 0.61% | Source attribute `CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `RESP` | `DOUBLE` | 0.61% | Source attribute `RESP` (DOUBLE; publisher has not released a separate field definition). |
| `RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `PTRAF` | `DOUBLE` | 0.61% | Source attribute `PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `PRE1960` | `INTEGER` | 0.0% | Source attribute `PRE1960` (INTEGER; publisher has not released a separate field definition). |
| `PRE1960PCT` | `DOUBLE` | 0.0% | Source attribute `PRE1960PCT` (DOUBLE; publisher has not released a separate field definition). |
| `PNPL` | `DOUBLE` | 0.61% | Source attribute `PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `PRMP` | `DOUBLE` | 0.61% | Source attribute `PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `PTSDF` | `DOUBLE` | 0.61% | Source attribute `PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `UST` | `DOUBLE` | 0.31% | Source attribute `UST` (DOUBLE; publisher has not released a separate field definition). |
| `PWDIS` | `DOUBLE` | 0.61% | Source attribute `PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PM25` | `DOUBLE` | 0.31% | Source attribute `D2_PM25` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PM25` | `DOUBLE` | 0.31% | Source attribute `D5_PM25` (DOUBLE; publisher has not released a separate field definition). |
| `D2_OZONE` | `DOUBLE` | 0.31% | Source attribute `D2_OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `D5_OZONE` | `DOUBLE` | 0.31% | Source attribute `D5_OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `D2_DSLPM` | `DOUBLE` | 0.61% | Source attribute `D2_DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `D5_DSLPM` | `DOUBLE` | 0.61% | Source attribute `D5_DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `D2_CANCER` | `DOUBLE` | 0.61% | Source attribute `D2_CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `D5_CANCER` | `DOUBLE` | 0.61% | Source attribute `D5_CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `D2_RESP` | `DOUBLE` | 0.61% | Source attribute `D2_RESP` (DOUBLE; publisher has not released a separate field definition). |
| `D5_RESP` | `DOUBLE` | 0.61% | Source attribute `D5_RESP` (DOUBLE; publisher has not released a separate field definition). |
| `D2_RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `D2_RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `D5_RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `D5_RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PTRAF` | `DOUBLE` | 0.61% | Source attribute `D2_PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PTRAF` | `DOUBLE` | 0.61% | Source attribute `D5_PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `D2_LDPNT` | `DOUBLE` | 0.0% | Source attribute `D2_LDPNT` (DOUBLE; publisher has not released a separate field definition). |
| `D5_LDPNT` | `DOUBLE` | 0.0% | Source attribute `D5_LDPNT` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PNPL` | `DOUBLE` | 0.61% | Source attribute `D2_PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PNPL` | `DOUBLE` | 0.61% | Source attribute `D5_PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PRMP` | `DOUBLE` | 0.61% | Source attribute `D2_PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PRMP` | `DOUBLE` | 0.61% | Source attribute `D5_PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PTSDF` | `DOUBLE` | 0.61% | Source attribute `D2_PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PTSDF` | `DOUBLE` | 0.61% | Source attribute `D5_PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `D2_UST` | `DOUBLE` | 0.31% | Source attribute `D2_UST` (DOUBLE; publisher has not released a separate field definition). |
| `D5_UST` | `DOUBLE` | 0.31% | Source attribute `D5_UST` (DOUBLE; publisher has not released a separate field definition). |
| `D2_PWDIS` | `DOUBLE` | 0.61% | Source attribute `D2_PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `D5_PWDIS` | `DOUBLE` | 0.61% | Source attribute `D5_PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `P_DEMOGIDX_2` | `INTEGER` | 0.0% | Demographic Index  (source field `P_DEMOGIDX_2`). |
| `P_DEMOGIDX_5` | `INTEGER` | 0.0% | Supplemental Demographic Index (source field `P_DEMOGIDX_5`). |
| `P_PEOPCOLORPCT` | `INTEGER` | 0.0% | People of color (source field `P_PEOPCOLORPCT`). |
| `P_LOWINCPCT` | `INTEGER` | 0.0% | Low Income (source field `P_LOWINCPCT`). |
| `P_UNEMPPCT` | `INTEGER` | 0.0% | Unemployment Rate (source field `P_UNEMPPCT`). |
| `P_LINGISOPCT` | `INTEGER` | 0.0% | Limited English Speaking (source field `P_LINGISOPCT`). |
| `P_LESSHSPCT` | `INTEGER` | 0.0% | Less Than High School Education (source field `P_LESSHSPCT`). |
| `P_UNDER5PCT` | `INTEGER` | 0.0% | Under Age 5 (source field `P_UNDER5PCT`). |
| `P_OVER64PCT` | `INTEGER` | 0.0% | Over Age 64 (source field `P_OVER64PCT`). |
| `P_LIFEEXPPCT` | `DOUBLE` | 1.53% | Low Life Expectancy (source field `P_LIFEEXPPCT`). |
| `P_PM25` | `DOUBLE` | 0.31% | Particulate Matter 2.5 (source field `P_PM25`). |
| `P_OZONE` | `DOUBLE` | 0.31% | Ozone (source field `P_OZONE`). |
| `P_DSLPM` | `DOUBLE` | 0.61% | Diesel Particulate Matter (source field `P_DSLPM`). |
| `P_CANCER` | `DOUBLE` | 0.61% | AirToxics Cancer Risk (source field `P_CANCER`). |
| `P_RESP` | `DOUBLE` | 0.61% | Air Toxics Respiratory HI (source field `P_RESP`). |
| `P_RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air (source field `P_RSEI_AIR`). |
| `P_PTRAF` | `DOUBLE` | 0.61% | Traffic Proximity (source field `P_PTRAF`). |
| `P_LDPNT` | `INTEGER` | 0.0% | Lead Paint (source field `P_LDPNT`). |
| `P_PNPL` | `DOUBLE` | 0.61% | Superfund Proximity (source field `P_PNPL`). |
| `P_PRMP` | `DOUBLE` | 0.61% | RMP Facility Proximity (source field `P_PRMP`). |
| `P_PTSDF` | `DOUBLE` | 0.61% | Hazardous Waste Proximity (source field `P_PTSDF`). |
| `P_UST` | `DOUBLE` | 0.31% | Underground Storage Tanks (source field `P_UST`). |
| `P_PWDIS` | `DOUBLE` | 0.61% | Wastewater Discharge (source field `P_PWDIS`). |
| `P_D2_PM25` | `DOUBLE` | 0.31% | Particulate Matter 2.5 EJ Index (source field `P_D2_PM25`). |
| `P_D5_PM25` | `DOUBLE` | 0.31% | Particulate Matter 2.5 Supplemental Index (source field `P_D5_PM25`). |
| `P_D2_OZONE` | `DOUBLE` | 0.31% | Ozone EJ Index (source field `P_D2_OZONE`). |
| `P_D5_OZONE` | `DOUBLE` | 0.31% | Ozone Supplemental Index (source field `P_D5_OZONE`). |
| `P_D2_DSLPM` | `DOUBLE` | 0.61% | Diesel Particulate Matter EJ Index (source field `P_D2_DSLPM`). |
| `P_D5_DSLPM` | `DOUBLE` | 0.61% | Diesel Particulate Matter Supplemental Index (source field `P_D5_DSLPM`). |
| `P_D2_CANCER` | `DOUBLE` | 0.61% | Air Toxics Cancer Risk EJ Index (source field `P_D2_CANCER`). |
| `P_D5_CANCER` | `DOUBLE` | 0.61% | Air Toxics Cancer Risk Supplemental Index (source field `P_D5_CANCER`). |
| `P_D2_RESP` | `DOUBLE` | 0.61% | Air Toxics Respiratory HI EJ Index (source field `P_D2_RESP`). |
| `P_D5_RESP` | `DOUBLE` | 0.61% | Air Toxics Respiratory HI Supplemental Index (source field `P_D5_RESP`). |
| `P_D2_RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air EJ Index (source field `P_D2_RSEI_AIR`). |
| `P_D5_RSEI_AIR` | `DOUBLE` | 0.31% | Toxic Releases to Air Supplemental Index (source field `P_D5_RSEI_AIR`). |
| `P_D2_PTRAF` | `DOUBLE` | 0.61% | Traffic Proximity EJ Index (source field `P_D2_PTRAF`). |
| `P_D5_PTRAF` | `DOUBLE` | 0.61% | Traffic Proximity Supplemental Index (source field `P_D5_PTRAF`). |
| `P_D2_LDPNT` | `INTEGER` | 0.0% | Lead Paint EJ Index (source field `P_D2_LDPNT`). |
| `P_D5_LDPNT` | `INTEGER` | 0.0% | Lead Paint Supplemental Index (source field `P_D5_LDPNT`). |
| `P_D2_PNPL` | `DOUBLE` | 0.61% | Superfund Proximity EJ Index (source field `P_D2_PNPL`). |
| `P_D5_PNPL` | `DOUBLE` | 0.61% | Superfund Proximity Supplemental Index (source field `P_D5_PNPL`). |
| `P_D2_PRMP` | `DOUBLE` | 0.61% | RMP Facility Proximity EJ Index (source field `P_D2_PRMP`). |
| `P_D5_PRMP` | `DOUBLE` | 0.61% | RMP Facility Proximity Supplemental Index (source field `P_D5_PRMP`). |
| `P_D2_PTSDF` | `DOUBLE` | 0.61% | Hazardous Waste Proximity EJ Index (source field `P_D2_PTSDF`). |
| `P_D5_PTSDF` | `DOUBLE` | 0.61% | Hazardous Waste Proximity Supplemental Index (source field `P_D5_PTSDF`). |
| `P_D2_UST` | `DOUBLE` | 0.31% | Underground Storage Tanks EJ Index (source field `P_D2_UST`). |
| `P_D5_UST` | `DOUBLE` | 0.31% | Underground Storage Tanks Supplemental Index (source field `P_D5_UST`). |
| `P_D2_PWDIS` | `DOUBLE` | 0.61% | Wastewater Discharge EJ Index (source field `P_D2_PWDIS`). |
| `P_D5_PWDIS` | `DOUBLE` | 0.61% | Wastewater Discharge Supplemental Index (source field `P_D5_PWDIS`). |
| `B_DEMOGIDX_2` | `INTEGER` | 0.0% | Source attribute `B_DEMOGIDX_2` (INTEGER; publisher has not released a separate field definition). |
| `B_DEMOGIDX_5` | `INTEGER` | 0.0% | Source attribute `B_DEMOGIDX_5` (INTEGER; publisher has not released a separate field definition). |
| `B_PEOPCOLORPCT` | `INTEGER` | 0.0% | Source attribute `B_PEOPCOLORPCT` (INTEGER; publisher has not released a separate field definition). |
| `B_LOWINCPCT` | `INTEGER` | 0.0% | Source attribute `B_LOWINCPCT` (INTEGER; publisher has not released a separate field definition). |
| `B_UNEMPPCT` | `INTEGER` | 0.0% | Source attribute `B_UNEMPPCT` (INTEGER; publisher has not released a separate field definition). |
| `B_LINGISOPCT` | `INTEGER` | 0.0% | Source attribute `B_LINGISOPCT` (INTEGER; publisher has not released a separate field definition). |
| `B_LESSHSPCT` | `INTEGER` | 0.0% | Source attribute `B_LESSHSPCT` (INTEGER; publisher has not released a separate field definition). |
| `B_UNDER5PCT` | `INTEGER` | 0.0% | Source attribute `B_UNDER5PCT` (INTEGER; publisher has not released a separate field definition). |
| `B_OVER64PCT` | `INTEGER` | 0.0% | Source attribute `B_OVER64PCT` (INTEGER; publisher has not released a separate field definition). |
| `B_LIFEEXPPCT` | `DOUBLE` | 1.53% | Source attribute `B_LIFEEXPPCT` (DOUBLE; publisher has not released a separate field definition). |
| `B_PM25` | `DOUBLE` | 0.31% | Source attribute `B_PM25` (DOUBLE; publisher has not released a separate field definition). |
| `B_OZONE` | `DOUBLE` | 0.31% | Source attribute `B_OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `B_DSLPM` | `DOUBLE` | 0.61% | Source attribute `B_DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `B_CANCER` | `DOUBLE` | 0.61% | Source attribute `B_CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `B_RESP` | `DOUBLE` | 0.61% | Source attribute `B_RESP` (DOUBLE; publisher has not released a separate field definition). |
| `B_RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `B_RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `B_PTRAF` | `DOUBLE` | 0.61% | Source attribute `B_PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `B_LDPNT` | `INTEGER` | 0.0% | Source attribute `B_LDPNT` (INTEGER; publisher has not released a separate field definition). |
| `B_PNPL` | `DOUBLE` | 0.61% | Source attribute `B_PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `B_PRMP` | `DOUBLE` | 0.61% | Source attribute `B_PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `B_PTSDF` | `DOUBLE` | 0.61% | Source attribute `B_PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `B_UST` | `DOUBLE` | 0.31% | Source attribute `B_UST` (DOUBLE; publisher has not released a separate field definition). |
| `B_PWDIS` | `DOUBLE` | 0.61% | Source attribute `B_PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_PM25` | `DOUBLE` | 0.31% | Source attribute `B_D2_PM25` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PM25` | `DOUBLE` | 0.31% | Source attribute `B_D5_PM25` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_OZONE` | `DOUBLE` | 0.31% | Source attribute `B_D2_OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_OZONE` | `DOUBLE` | 0.31% | Source attribute `B_D5_OZONE` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_DSLPM` | `DOUBLE` | 0.61% | Source attribute `B_D2_DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_DSLPM` | `DOUBLE` | 0.61% | Source attribute `B_D5_DSLPM` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_CANCER` | `DOUBLE` | 0.61% | Source attribute `B_D2_CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_CANCER` | `DOUBLE` | 0.61% | Source attribute `B_D5_CANCER` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_RESP` | `DOUBLE` | 0.61% | Source attribute `B_D2_RESP` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_RESP` | `DOUBLE` | 0.61% | Source attribute `B_D5_RESP` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `B_D2_RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_RSEI_AIR` | `DOUBLE` | 0.31% | Source attribute `B_D5_RSEI_AIR` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_PTRAF` | `DOUBLE` | 0.61% | Source attribute `B_D2_PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PTRAF` | `DOUBLE` | 0.61% | Source attribute `B_D5_PTRAF` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_LDPNT` | `INTEGER` | 0.0% | Source attribute `B_D2_LDPNT` (INTEGER; publisher has not released a separate field definition). |
| `B_D5_LDPNT` | `INTEGER` | 0.0% | Source attribute `B_D5_LDPNT` (INTEGER; publisher has not released a separate field definition). |
| `B_D2_PNPL` | `DOUBLE` | 0.61% | Source attribute `B_D2_PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PNPL` | `DOUBLE` | 0.61% | Source attribute `B_D5_PNPL` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_PRMP` | `DOUBLE` | 0.61% | Source attribute `B_D2_PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PRMP` | `DOUBLE` | 0.61% | Source attribute `B_D5_PRMP` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_PTSDF` | `DOUBLE` | 0.61% | Source attribute `B_D2_PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PTSDF` | `DOUBLE` | 0.61% | Source attribute `B_D5_PTSDF` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_UST` | `DOUBLE` | 0.31% | Source attribute `B_D2_UST` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_UST` | `DOUBLE` | 0.31% | Source attribute `B_D5_UST` (DOUBLE; publisher has not released a separate field definition). |
| `B_D2_PWDIS` | `DOUBLE` | 0.61% | Source attribute `B_D2_PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `B_D5_PWDIS` | `DOUBLE` | 0.61% | Source attribute `B_D5_PWDIS` (DOUBLE; publisher has not released a separate field definition). |
| `T_DEMOGIDX_2` | `VARCHAR` | 0.0% | Demographic Index  (source field `T_DEMOGIDX_2`). |
| `T_DEMOGIDX_5` | `VARCHAR` | 0.0% | Supplemental Demographic Index (source field `T_DEMOGIDX_5`). |
| `T_PEOPCOLORPCT` | `VARCHAR` | 0.0% | People of color (source field `T_PEOPCOLORPCT`). |
| `T_LOWINCPCT` | `VARCHAR` | 0.0% | Low Income (source field `T_LOWINCPCT`). |
| `T_UNEMPPCT` | `VARCHAR` | 0.0% | Unemployment Rate (source field `T_UNEMPPCT`). |
| `T_LINGISOPCT` | `VARCHAR` | 0.0% | Limited English Speaking (source field `T_LINGISOPCT`). |
| `T_LESSHSPCT` | `VARCHAR` | 0.0% | Less Than High School Education (source field `T_LESSHSPCT`). |
| `T_UNDER5PCT` | `VARCHAR` | 0.0% | Under Age 5 (source field `T_UNDER5PCT`). |
| `T_OVER64PCT` | `VARCHAR` | 0.0% | Over Age 64 (source field `T_OVER64PCT`). |
| `T_LIFEEXPPCT` | `VARCHAR` | 0.0% | Low Life Expectancy (source field `T_LIFEEXPPCT`). |
| `T_PM25` | `VARCHAR` | 0.0% | Particulate Matter 2.5 (source field `T_PM25`). |
| `T_OZONE` | `VARCHAR` | 0.0% | Ozone (source field `T_OZONE`). |
| `T_DSLPM` | `VARCHAR` | 0.0% | Diesel Particulate Matter (source field `T_DSLPM`). |
| `T_CANCER` | `VARCHAR` | 0.0% | AirToxics Cancer Risk (source field `T_CANCER`). |
| `T_RESP` | `VARCHAR` | 0.0% | Air Toxics Respiratory HI (source field `T_RESP`). |
| `T_RSEI_AIR` | `VARCHAR` | 0.0% | Toxic Releases to Air (source field `T_RSEI_AIR`). |
| `T_PTRAF` | `VARCHAR` | 0.0% | Traffic Proximity (source field `T_PTRAF`). |
| `T_LDPNT` | `VARCHAR` | 0.0% | Lead Paint (source field `T_LDPNT`). |
| `T_PNPL` | `VARCHAR` | 0.0% | Superfund Proximity (source field `T_PNPL`). |
| `T_PRMP` | `VARCHAR` | 0.0% | RMP Facility Proximity (source field `T_PRMP`). |
| `T_PTSDF` | `VARCHAR` | 0.0% | Hazardous Waste Proximity (source field `T_PTSDF`). |
| `T_UST` | `VARCHAR` | 0.0% | Underground Storage Tanks (source field `T_UST`). |
| `T_PWDIS` | `VARCHAR` | 0.0% | Wastewater Discharge (source field `T_PWDIS`). |
| `T_D2_PM25` | `VARCHAR` | 0.0% | Particulate Matter 2.5 EJ Index (source field `T_D2_PM25`). |
| `T_D5_PM25` | `VARCHAR` | 0.0% | Particulate Matter 2.5 Supplemental Index (source field `T_D5_PM25`). |
| `T_D2_OZONE` | `VARCHAR` | 0.0% | Ozone EJ Index (source field `T_D2_OZONE`). |
| `T_D5_OZONE` | `VARCHAR` | 0.0% | Ozone Supplemental Index (source field `T_D5_OZONE`). |
| `T_D2_DSLPM` | `VARCHAR` | 0.0% | Diesel Particulate Matter EJ Index (source field `T_D2_DSLPM`). |
| `T_D5_DSLPM` | `VARCHAR` | 0.0% | Diesel Particulate Matter Supplemental Index (source field `T_D5_DSLPM`). |
| `T_D2_CANCER` | `VARCHAR` | 0.0% | Air Toxics Cancer Risk EJ Index (source field `T_D2_CANCER`). |
| `T_D5_CANCER` | `VARCHAR` | 0.0% | Air Toxics Cancer Risk Supplemental Index (source field `T_D5_CANCER`). |
| `T_D2_RESP` | `VARCHAR` | 0.0% | Air Toxics Respiratory HI EJ Index (source field `T_D2_RESP`). |
| `T_D5_RESP` | `VARCHAR` | 0.0% | Air Toxics Respiratory HI Supplemental Index (source field `T_D5_RESP`). |
| `T_D2_RSEI_AIR` | `VARCHAR` | 0.0% | Toxic Releases to Air EJ Index (source field `T_D2_RSEI_AIR`). |
| `T_D5_RSEI_AIR` | `VARCHAR` | 0.0% | Toxic Releases to Air Supplemental Index (source field `T_D5_RSEI_AIR`). |
| `T_D2_PTRAF` | `VARCHAR` | 0.0% | Traffic Proximity EJ Index (source field `T_D2_PTRAF`). |
| `T_D5_PTRAF` | `VARCHAR` | 0.0% | Traffic Proximity Supplemental Index (source field `T_D5_PTRAF`). |
| `T_D2_LDPNT` | `VARCHAR` | 0.0% | Lead Paint EJ Index (source field `T_D2_LDPNT`). |
| `T_D5_LDPNT` | `VARCHAR` | 0.0% | Lead Paint Supplemental Index (source field `T_D5_LDPNT`). |
| `T_D2_PNPL` | `VARCHAR` | 0.0% | Superfund Proximity EJ Index (source field `T_D2_PNPL`). |
| `T_D5_PNPL` | `VARCHAR` | 0.0% | Superfund Proximity Supplemental Index (source field `T_D5_PNPL`). |
| `T_D2_PRMP` | `VARCHAR` | 0.0% | RMP Facility Proximity EJ Index (source field `T_D2_PRMP`). |
| `T_D5_PRMP` | `VARCHAR` | 0.0% | RMP Facility Proximity Supplemental Index (source field `T_D5_PRMP`). |
| `T_D2_PTSDF` | `VARCHAR` | 0.0% | Hazardous Waste Proximity EJ Index (source field `T_D2_PTSDF`). |
| `T_D5_PTSDF` | `VARCHAR` | 0.0% | Hazardous Waste Proximity Supplemental Index (source field `T_D5_PTSDF`). |
| `T_D2_UST` | `VARCHAR` | 0.0% | Underground Storage Tanks EJ Index (source field `T_D2_UST`). |
| `T_D5_UST` | `VARCHAR` | 0.0% | Underground Storage Tanks Supplemental Index (source field `T_D5_UST`). |
| `T_D2_PWDIS` | `VARCHAR` | 0.0% | Wastewater Discharge EJ Index (source field `T_D2_PWDIS`). |
| `T_D5_PWDIS` | `VARCHAR` | 0.0% | Wastewater Discharge Supplemental Index (source field `T_D5_PWDIS`). |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `AREAWATER` | `INTEGER` | 0.0% | Source attribute `AREAWATER` (INTEGER; publisher has not released a separate field definition). |
| `NPL_CNT` | `INTEGER` | 0.0% | Source attribute `NPL_CNT` (INTEGER; publisher has not released a separate field definition). |
| `TSDF_CNT` | `INTEGER` | 0.0% | Source attribute `TSDF_CNT` (INTEGER; publisher has not released a separate field definition). |
| `EXCEED_COUNT_80` | `INTEGER` | 0.0% | EJ Indexes Over 80 Percentile (source field `EXCEED_COUNT_80`). |
| `EXCEED_COUNT_80_SUP` | `INTEGER` | 0.0% | Supplemental Indexes Over 80 Percentile (source field `EXCEED_COUNT_80_SUP`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Environmental Protection Agency (EPA)
- **Upstream source:** [https://pedp-ejscreen.azurewebsites.net/](https://pedp-ejscreen.azurewebsites.net/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
