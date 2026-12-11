# EPA National Walkability Index by Block Group (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/epa-walkability-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US EPA Smart Location Database National Walkability Index (1–20 score) across 224 Census 2010 block groups in Cameron County, Texas, incorporating intersection density, proximity to transit stops, and employment/household land-use mix.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/epa-walkability-cameron/epa-walkability-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `GEOID10` | `VARCHAR` | 0.0% | Census block group 12-digit FIPS code (2010) (source field `GEOID10`). |
| `GEOID20` | `VARCHAR` | 0.0% | Census block group 12-digit FIPS code (2018) (source field `GEOID20`). |
| `STATEFP` | `VARCHAR` | 0.0% | State FIPS code (source field `STATEFP`). |
| `COUNTYFP` | `VARCHAR` | 0.0% | County FIPS code (source field `COUNTYFP`). |
| `TRACTCE` | `VARCHAR` | 0.0% | Census tract FIPS code in which CBG resides (source field `TRACTCE`). |
| `BLKGRPCE` | `VARCHAR` | 0.0% | Census block group FIPS code in which CBG resides (source field `BLKGRPCE`). |
| `CSA` | `VARCHAR` | 0.0% | Combined Statistical Area (CSA) Code (source field `CSA`). |
| `CSA_Name` | `VARCHAR` | 0.0% | Name of CSA in which CBG resides (source field `CSA_Name`). |
| `CBSA` | `VARCHAR` | 0.0% | FIPS for Core-Based Statistical Area (CBSA) in which CBG resides (source field `CBSA`). |
| `CBSA_Name` | `VARCHAR` | 0.0% | Name of CBSA in which CBG resides (source field `CBSA_Name`). |
| `CBSA_POP` | `INTEGER` | 0.0% | Total population in CBSA (source field `CBSA_POP`). |
| `CBSA_EMP` | `INTEGER` | 0.0% | Total employment in CBSA (source field `CBSA_EMP`). |
| `CBSA_WRK` | `INTEGER` | 0.0% | Total number of workers that live in CBSA (source field `CBSA_WRK`). |
| `Ac_Total` | `DOUBLE` | 0.0% | Total geometric area (acres) of the CBG (source field `Ac_Total`). |
| `Ac_Water` | `DOUBLE` | 0.0% | Total water area (acres) (source field `Ac_Water`). |
| `Ac_Land` | `DOUBLE` | 0.0% | Total land area (acres) (source field `Ac_Land`). |
| `Ac_Unpr` | `DOUBLE` | 0.0% | Total land area (acres) that is not protected from development (i.e., not a park, natural area or conservation area) (source field `Ac_Unpr`). |
| `TotPop` | `INTEGER` | 0.0% | Population, 2018 (source field `TotPop`). |
| `CountHU` | `INTEGER` | 0.0% | Housing units, 2018 (source field `CountHU`). |
| `HH` | `INTEGER` | 0.0% | Households (occupied housing units), 2018 (source field `HH`). |
| `P_WrkAge` | `DOUBLE` | 0.0% | Percent of population that is working aged 18 to 64 years, 2018 (source field `P_WrkAge`). |
| `AutoOwn0` | `INTEGER` | 0.0% | Number of households in CBG that own zero automobiles, 2018 (source field `AutoOwn0`). |
| `Pct_AO0` | `DOUBLE` | 0.0% | Percent of zero-car households in CBG, 2018 (source field `Pct_AO0`). |
| `AutoOwn1` | `INTEGER` | 0.0% | Number of households in CBG that own one automobile, 2018 (source field `AutoOwn1`). |
| `Pct_AO1` | `DOUBLE` | 0.0% | Percent of one-car households in CBG, 2018 (source field `Pct_AO1`). |
| `AutoOwn2p` | `INTEGER` | 0.0% | Number of households in CBG that own two or more automobiles, 2018 (source field `AutoOwn2p`). |
| `Pct_AO2p` | `DOUBLE` | 0.0% | Percent of two-plus-car households in CBG, 2018 (source field `Pct_AO2p`). |
| `Workers` | `INTEGER` | 0.0% | Count of workers in CBG (home location), 2017 (source field `Workers`). |
| `R_LowWageWk` | `INTEGER` | 0.0% | Count of workers earning $1250/month or less (home location), 2017 (source field `R_LowWageWk`). |
| `R_MedWageWk` | `INTEGER` | 0.0% | Count of workers earning more than $1250/month but less than $3333/month (home location), 2017 (source field `R_MedWageWk`). |
| `R_HiWageWk` | `INTEGER` | 0.0% | Count of workers earning $3333/month or more (home location), 2017 (source field `R_HiWageWk`). |
| `R_PCTLOWWAGE` | `DOUBLE` | 0.0% | Percent of low wage workers in a CBG (home location), 2017 (source field `R_PCTLOWWAGE`). |
| `TotEmp` | `INTEGER` | 0.0% | Total employment, 2017 (source field `TotEmp`). |
| `E5_Ret` | `INTEGER` | 0.0% | Retail jobs within a 5-tier employment classification scheme  (source field `E5_Ret`). |
| `E5_Off` | `INTEGER` | 0.0% | Office jobs within a 5-tier employment classification scheme (source field `E5_Off`). |
| `E5_Ind` | `INTEGER` | 0.0% | Industrial jobs within a 5-tier employment classification scheme  (source field `E5_Ind`). |
| `E5_Svc` | `INTEGER` | 0.0% | Service jobs within a 5-tier employment classification scheme  (source field `E5_Svc`). |
| `E5_Ent` | `INTEGER` | 0.0% | Entertainment jobs within a 5-tier employment classification scheme  (source field `E5_Ent`). |
| `E8_Ret` | `INTEGER` | 0.0% | Retail jobs within an 8-tier employment classification scheme  (source field `E8_Ret`). |
| `E8_off` | `INTEGER` | 0.0% | Office jobs within an 8-tier employment classification scheme  (source field `E8_off`). |
| `E8_Ind` | `INTEGER` | 0.0% | Industrial jobs within an 8-tier employment classification scheme  (source field `E8_Ind`). |
| `E8_Svc` | `INTEGER` | 0.0% | Service jobs within an 8-tier employment classification scheme  (source field `E8_Svc`). |
| `E8_Ent` | `INTEGER` | 0.0% | Entertainment jobs within an 8-tier employment classification scheme  (source field `E8_Ent`). |
| `E8_Ed` | `INTEGER` | 0.0% | Education jobs within an 8-tier employment classification scheme  (source field `E8_Ed`). |
| `E8_Hlth` | `INTEGER` | 0.0% | Health care jobs within an 8-tier employment classification scheme  (source field `E8_Hlth`). |
| `E8_Pub` | `INTEGER` | 0.0% | Public administration jobs within an 8-tier employment classification scheme  (source field `E8_Pub`). |
| `E_LowWageWk` | `INTEGER` | 0.0% | Number of workers earning $1250/month or less (work location), 2017 (source field `E_LowWageWk`). |
| `E_MedWageWk` | `INTEGER` | 0.0% | Number of workers earning more than $1250/month but less than $3333/month (work location), 2017 (source field `E_MedWageWk`). |
| `E_HiWageWk` | `INTEGER` | 0.0% | Numberof workers earning $3333/month or more (work location), 2017 (source field `E_HiWageWk`). |
| `E_PctLowWage` | `DOUBLE` | 0.0% | Percent LowWageWk of total #workers in a CBG (work location), 2017 (source field `E_PctLowWage`). |
| `D1A` | `DOUBLE` | 0.0% | Gross residential density (HU/acre) on unprotected land (source field `D1A`). |
| `D1B` | `DOUBLE` | 0.0% | Gross population density (people/acre) on unprotected land (source field `D1B`). |
| `D1C` | `DOUBLE` | 0.0% | Gross employment density (jobs/acre) on unprotected land (source field `D1C`). |
| `D1C5_RET` | `DOUBLE` | 0.0% | Gross retail (5-tier) employment density (jobs/acre) on unprotected land (source field `D1C5_RET`). |
| `D1C5_OFF` | `DOUBLE` | 0.0% | Gross office (5-tier) employment density (jobs/acre) on unprotected land (source field `D1C5_OFF`). |
| `D1C5_IND` | `DOUBLE` | 0.0% | Gross industrial (5-tier) employment density (jobs/acre) on unprotected land (source field `D1C5_IND`). |
| `D1C5_SVC` | `DOUBLE` | 0.0% | Gross service (5-tier) employment density (jobs/acre) on unprotected land (source field `D1C5_SVC`). |
| `D1C5_ENT` | `DOUBLE` | 0.0% | Gross entertainment (5-tier) employment density (jobs/acre) on unprotected land (source field `D1C5_ENT`). |
| `D1C8_RET` | `DOUBLE` | 0.0% | Gross retail (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_RET`). |
| `D1C8_OFF` | `DOUBLE` | 0.0% | Gross office (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_OFF`). |
| `D1C8_IND` | `DOUBLE` | 0.0% | Gross industrial (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_IND`). |
| `D1C8_SVC` | `DOUBLE` | 0.0% | Gross service (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_SVC`). |
| `D1C8_ENT` | `DOUBLE` | 0.0% | Gross entertainment (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_ENT`). |
| `D1C8_ED` | `DOUBLE` | 0.0% | Gross education(8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_ED`). |
| `D1C8_HLTH` | `DOUBLE` | 0.0% | Gross health care (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_HLTH`). |
| `D1C8_PUB` | `DOUBLE` | 0.0% | Gross retail (8-tier) employment density (jobs/acre) on unprotected land (source field `D1C8_PUB`). |
| `D1D` | `DOUBLE` | 0.0% | Gross activity density (employment + HUs) on unprotected land (source field `D1D`). |
| `D1_FLAG` | `INTEGER` | 0.0% | Flag indicating that density metrics are based on total CBG land acreage rather than unprotected acreage (source field `D1_FLAG`). |
| `D2A_JPHH` | `DOUBLE` | 0.0% | Jobs per household (source field `D2A_JPHH`). |
| `D2B_E5MIX` | `DOUBLE` | 0.0% | 5-tier employment entropy (denominator set to observed employment types in the CBG) (source field `D2B_E5MIX`). |
| `D2B_E5MIXA` | `DOUBLE` | 0.0% | 5-tier employment entropy (denominator set to the static 5 employment types in the CBG) (source field `D2B_E5MIXA`). |
| `D2B_E8MIX` | `DOUBLE` | 0.0% | 8-tier employment entropy (denominator set to observed employment types in the CBG) (source field `D2B_E8MIX`). |
| `D2B_E8MIXA` | `DOUBLE` | 0.0% | 8-tier employment entropy (denominator set to the static 8 employment types in the CBG) (source field `D2B_E8MIXA`). |
| `D2A_EPHHM` | `DOUBLE` | 0.0% | Employment and household entropy (source field `D2A_EPHHM`). |
| `D2C_TRPMX1` | `DOUBLE` | 0.0% | Employment and Household entropy (based on vehicle trip production and trip attractions including all 5 employment categories) (source field `D2C_TRPMX1`). |
| `D2C_TRPMX2` | `DOUBLE` | 0.0% | Employment and Household Entropy calculations, based on trips production and trip attractions including 4 of the 5 employment categories (excluding industrial) (source field `D2C_TRPMX2`). |
| `D2C_TRIPEQ` | `DOUBLE` | 0.0% | Trip productions and trip attractions equilibrium index; the closer to one, the more balanced the trip making (source field `D2C_TRIPEQ`). |
| `D2R_JOBPOP` | `DOUBLE` | 0.0% | Regional Diversity. Standard calculation based on population and total employment: Deviation of CBG ratio of jobs/pop from the regional average ratio of jobs/pop (source field `D2R_JOBPOP`). |
| `D2R_WRKEMP` | `DOUBLE` | 0.0% | Household Workers per Job, as compared to the region: Deviation of CBG ratio of household workers/job from regional average ratio of household workers/job (source field `D2R_WRKEMP`). |
| `D2A_WRKEMP` | `DOUBLE` | 0.0% | Household Workers per Job, by CBG (source field `D2A_WRKEMP`). |
| `D2C_WREMLX` | `DOUBLE` | 0.0% | Household Workers per Job Equilibrium Index; the closer to one the more balanced the resident workers and jobs in the CBG. (source field `D2C_WREMLX`). |
| `D3A` | `DOUBLE` | 0.0% | Total road network density (source field `D3A`). |
| `D3AAO` | `DOUBLE` | 0.0% | Network density in terms of facility miles of auto-oriented links per square mile (source field `D3AAO`). |
| `D3AMM` | `DOUBLE` | 0.0% | Network density in terms of facility miles of multi-modal links per square mile (source field `D3AMM`). |
| `D3APO` | `DOUBLE` | 0.0% | Network density in terms of facility miles of pedestrian-oriented links per square mile (source field `D3APO`). |
| `D3B` | `DOUBLE` | 0.0% | Street intersection density (weighted, auto-oriented intersections eliminated) (source field `D3B`). |
| `D3BAO` | `DOUBLE` | 0.0% | Intersection density in terms of auto-oriented intersections per square mile (source field `D3BAO`). |
| `D3BMM3` | `DOUBLE` | 0.0% | Intersection density in terms of multi-modal intersections having three legs per square mile (source field `D3BMM3`). |
| `D3BMM4` | `DOUBLE` | 0.0% | Intersection density in terms of multi-modal intersections having four or more legs per square mile (source field `D3BMM4`). |
| `D3BPO3` | `DOUBLE` | 0.0% | Intersection density in terms of pedestrian-oriented intersections having three legs per square mile (source field `D3BPO3`). |
| `D3BPO4` | `DOUBLE` | 0.0% | Intersection density in terms of pedestrian-oriented intersections having four or more legs per square mile (source field `D3BPO4`). |
| `D4A` | `BIGINT` | 100.0% | Distance from the population-weighted centroid to nearest transit stop (meters) (source field `D4A`). |
| `D4B025` | `INTEGER` | 0.0% | Proportion of CBG employment within ¼ mile of fixed-guideway transit stop (source field `D4B025`). |
| `D4B050` | `INTEGER` | 0.0% | Proportion of CBG employment within ½ mile of fixed-guideway transit stop (source field `D4B050`). |
| `D4C` | `BIGINT` | 100.0% | Aggregate frequency of transit service within 0.25 miles of CBG boundary per hour during evening peak period (source field `D4C`). |
| `D4D` | `BIGINT` | 100.0% | Aggregate frequency of transit service [D4c] per square mile (source field `D4D`). |
| `D4E` | `BIGINT` | 100.0% | Aggregate frequency of transit service [D4c] per capita (source field `D4E`). |
| `D5AR` | `INTEGER` | 0.0% | Jobs within 45 minutes auto travel time, time- decay (network travel time) weighted (source field `D5AR`). |
| `D5AE` | `INTEGER` | 0.0% | Working age population within 45 minutes auto travel time, time-decay (network travel time) weighted (source field `D5AE`). |
| `D5BR` | `BIGINT` | 100.0% | Jobs within 45-minute transit commute, distance decay (walk network travel time, GTFS schedules) weighted (source field `D5BR`). |
| `D5BE` | `BIGINT` | 100.0% | Working age population within 45-minute transit commute, time decay (walk network travel time, GTFS schedules) weighted (source field `D5BE`). |
| `D5CR` | `DOUBLE` | 0.0% | Proportional Accessibility to Regional Destinations - Auto: Employment accessibility expressed as a ratio of total CBSA accessibility (source field `D5CR`). |
| `D5CRI` | `DOUBLE` | 0.0% | Regional Centrality Index – Auto: CBG [D5cr] score relative to max CBSA [D5cr] score (source field `D5CRI`). |
| `D5CE` | `DOUBLE` | 0.0% | Proportional Accessibility to Regional Destinations - Auto: Working age population accessibility expressed as a ratio of total CBSA accessibility (source field `D5CE`). |
| `D5CEI` | `DOUBLE` | 0.0% | Regional Centrality Index – Auto: CBG [D5ce] score relative to max CBSA [D5ce] score (source field `D5CEI`). |
| `D5DR` | `BIGINT` | 100.0% | Proportional Accessibility of Regional Destinations - Transit: Employment accessibility expressed as a ratio of total MSA accessibility (source field `D5DR`). |
| `D5DRI` | `BIGINT` | 100.0% | Regional Centrality Index – Transit: CBG [D5dr] score relative to max CBSA [D5dr] score (source field `D5DRI`). |
| `D5DE` | `BIGINT` | 100.0% | Proportional Accessibility of Regional Destinations - Transit: Working age population accessibility expressed as a ratio of total MSA accessibility (source field `D5DE`). |
| `D5DEI` | `BIGINT` | 100.0% | Regional Centrality Index – Transit: CBG [D5de] score relative to max CBSA [D5de] score (source field `D5DEI`). |
| `D2A_Ranked` | `INTEGER` | 0.0% | Quantile ranked order (1-20) of [D2a_EpHHm] from lowest to highest (source field `D2A_Ranked`). |
| `D2B_Ranked` | `INTEGER` | 0.0% | Quantile ranked order (1-20) of [D2b_E8MixA] from lowest to highest (source field `D2B_Ranked`). |
| `D3B_Ranked` | `INTEGER` | 0.0% | Quantile ranked order (1-20) of [D3b] from lowest to highest (source field `D3B_Ranked`). |
| `D4A_Ranked` | `INTEGER` | 0.0% | Quantile ranked order (1,13-20)  of [D4a] from lowest to highest (source field `D4A_Ranked`). |
| `NatWalkInd` | `DOUBLE` | 0.0% | Walkability Index (source field `NatWalkInd`). |
| `Region` | `VARCHAR` | 0.0% | Region used to normalize vehicle miles traveled (source field `Region`). |
| `Households` | `INTEGER` | 0.0% | Number of households (source field `Households`). |
| `Workers_1` | `INTEGER` | 0.0% | Number of workers (source field `Workers_1`). |
| `Residents` | `INTEGER` | 0.0% | Number of residents (source field `Residents`). |
| `Drivers` | `DOUBLE` | 0.0% | Number of drivers (source field `Drivers`). |
| `Vehicles` | `DOUBLE` | 10.71% | Number of vehicles available (source field `Vehicles`). |
| `White` | `INTEGER` | 0.0% | Number of white residents (source field `White`). |
| `Male` | `INTEGER` | 0.0% | Number of male residents (source field `Male`). |
| `Lowwage` | `INTEGER` | 0.0% | Number of of low wage residents (source field `Lowwage`). |
| `Medwage` | `INTEGER` | 0.0% | Number of medium wage residents (source field `Medwage`). |
| `Highwage` | `INTEGER` | 0.0% | Number of high wage residents (source field `Highwage`). |
| `W_P_Lowwage` | `DOUBLE` | 0.0% | Percent low wage workers (workplace) (source field `W_P_Lowwage`). |
| `W_P_Medwage` | `DOUBLE` | 0.0% | Percent medium wage workers (workplace) (source field `W_P_Medwage`). |
| `W_P_Highwage` | `DOUBLE` | 0.0% | Percent of high wage workers (workplace) (source field `W_P_Highwage`). |
| `GasPrice` | `INTEGER` | 0.0% | 2020 statewide average gas price (cents) (source field `GasPrice`). |
| `logd1a` | `DOUBLE` | 0.0% | Log of D1a (residential density) (source field `logd1a`). |
| `logd1c` | `DOUBLE` | 0.0% | Log of D1c (employment density) (source field `logd1c`). |
| `logd3aao` | `DOUBLE` | 0.0% | Log of D3aao (auto network density) (source field `logd3aao`). |
| `logd3apo` | `DOUBLE` | 0.0% | Log of D3apo (pedestrian network density) (source field `logd3apo`). |
| `d4bo25` | `INTEGER` | 0.0% | D4b025 (1/4 mile job accessibility to fixed guideway transit) (source field `d4bo25`). |
| `d5dei_1` | `INTEGER` | 0.0% | D5dei (Regional centrality index - transit) (source field `d5dei_1`). |
| `logd4d` | `INTEGER` | 0.0% | Log of D4d (frequency of transit service) (source field `logd4d`). |
| `UPTpercap` | `INTEGER` | 0.0% | Unlinked passenger trips per capita for the CBSA (source field `UPTpercap`). |
| `B_C_constant` | `DOUBLE` | 0.0% | Constant Beta value, commute VMT model (source field `B_C_constant`). |
| `B_C_male` | `DOUBLE` | 0.0% | Male Beta value, commute VMT model (source field `B_C_male`). |
| `B_C_ld1c` | `DOUBLE` | 0.0% | Logd1c Beta value, commute VMT model (source field `B_C_ld1c`). |
| `B_C_drvmveh` | `DOUBLE` | 0.0% | Drivers minus vehicles Beta value, commute VMT model (source field `B_C_drvmveh`). |
| `B_C_ld1a` | `DOUBLE` | 0.0% | Logd1a Beta value, commute VMT model (source field `B_C_ld1a`). |
| `B_C_ld3apo` | `DOUBLE` | 0.0% | Logd3apo Beta value, commute VMT model (source field `B_C_ld3apo`). |
| `B_C_inc1` | `DOUBLE` | 0.0% | Low wage Beta value, commute VMT model (source field `B_C_inc1`). |
| `B_C_gasp` | `DOUBLE` | 0.0% | Fuel price Beta value, commute VMT model (source field `B_C_gasp`). |
| `B_N_constant` | `DOUBLE` | 0.0% | Constant Beta value, non-commute VMT model (source field `B_N_constant`). |
| `B_N_inc2` | `DOUBLE` | 0.0% | Medium wage Beta value, non-commute VMT model (source field `B_N_inc2`). |
| `B_N_inc3` | `DOUBLE` | 0.0% | High wage Beta value, non-commute VMT model (source field `B_N_inc3`). |
| `B_N_white` | `DOUBLE` | 0.0% | White Beta value, non-commute VMT model (source field `B_N_white`). |
| `B_N_male` | `DOUBLE` | 0.0% | Male Beta value, non-commute VMT model (source field `B_N_male`). |
| `B_N_drvmveh` | `DOUBLE` | 0.0% | Drivers minus vehicles Beta value, non-commute VMT model (source field `B_N_drvmveh`). |
| `B_N_gasp` | `DOUBLE` | 0.0% | Fuel price Beta value, non-commute VMT model (source field `B_N_gasp`). |
| `B_N_ld1a` | `DOUBLE` | 0.0% | Logd1a Beta value, non-commute VMT model (source field `B_N_ld1a`). |
| `B_N_ld1c` | `DOUBLE` | 0.0% | Logd1c Beta value, non-commute VMT model (source field `B_N_ld1c`). |
| `B_N_ld3aao` | `DOUBLE` | 0.0% | Logd3aao Beta value, non-commute VMT model (source field `B_N_ld3aao`). |
| `B_N_ld3apo` | `DOUBLE` | 0.0% | Logd3apo Beta value, non-commute VMT model (source field `B_N_ld3apo`). |
| `B_N_d4bo25` | `DOUBLE` | 0.0% | D4b025 Beta value, non-commute VMT model (source field `B_N_d4bo25`). |
| `B_N_d5dei` | `DOUBLE` | 0.0% | D5dei Beta value, non-commute VMT model (source field `B_N_d5dei`). |
| `B_N_UPTpc` | `DOUBLE` | 0.0% | UPTC Beta value, non-commute VMT model (source field `B_N_UPTpc`). |
| `C_R_Households` | `INTEGER` | 0.0% | # of households in the county (source field `C_R_Households`). |
| `C_R_Pop` | `INTEGER` | 0.0% | # of residents in the county (source field `C_R_Pop`). |
| `C_R_Workers` | `INTEGER` | 0.0% | # of workers living in the county (source field `C_R_Workers`). |
| `C_R_Drivers` | `INTEGER` | 0.0% | # of drivers in the county (source field `C_R_Drivers`). |
| `C_R_Vehicles` | `INTEGER` | 0.0% | # of vehicles available in the county (source field `C_R_Vehicles`). |
| `C_R_White` | `DOUBLE` | 0.0% | Percent white in the county (source field `C_R_White`). |
| `C_R_Male` | `DOUBLE` | 0.0% | Percent male in the county (source field `C_R_Male`). |
| `C_R_Lowwage` | `DOUBLE` | 0.0% | Percent low wage workers living in the county (source field `C_R_Lowwage`). |
| `C_R_Medwage` | `DOUBLE` | 0.0% | Percent medium wage workers living in the county (source field `C_R_Medwage`). |
| `C_R_Highwage` | `DOUBLE` | 0.0% | Percent high wage workers living in the county (source field `C_R_Highwage`). |
| `C_R_DrmV` | `DOUBLE` | 0.0% | Household drivers minus vehicles available, county average (source field `C_R_DrmV`). |
| `NonCom_VMT_Per_Worker` | `DOUBLE` | 0.0% | Mean non-commute VMT per worker (by workplace ) (source field `NonCom_VMT_Per_Worker`). |
| `Com_VMT_Per_Worker` | `DOUBLE` | 0.0% | Mean commute VMT per worker (by workplace ) (source field `Com_VMT_Per_Worker`). |
| `VMT_per_worker` | `DOUBLE` | 0.0% | Mean total work-related VMT per worker (by workplace ) (source field `VMT_per_worker`). |
| `VMT_tot_min` | `DOUBLE` | 0.0% | Minimum average daily VMT per worker per worker among all block groups within the same county (source field `VMT_tot_min`). |
| `VMT_tot_max` | `DOUBLE` | 0.0% | Maximum average daily VMT per worker among all block groups within the same county (source field `VMT_tot_max`). |
| `VMT_tot_avg` | `DOUBLE` | 0.0% | Weighted average daily VMT per worker among all block groups within the same county (source field `VMT_tot_avg`). |
| `GHG_per_worker` | `DOUBLE` | 0.0% | Estimated average daily GHG generated by a worker in a workplace block group  (source field `GHG_per_worker`). |
| `Annual_GHG` | `DOUBLE` | 0.0% | Annual_GHGTotal estimated annual GHG generated by a worker (over 260 days) within a block group (source field `Annual_GHG`). |
| `Shape_Length` | `DOUBLE` | 0.0% | Source attribute `Shape_Length` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_Area` | `DOUBLE` | 0.0% | Source attribute `Shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `SLC_score` | `DOUBLE` | 0.0% | Source attribute `SLC_score` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- EPA `-99999` no-transit-data sentinels across all 10 transit accessibility columns (`D4A`, `D4C`, `D4D`, `D4E`, `D5BR`, `D5BE`, `D5DR`, `D5DRI`, `D5DE`, `D5DEI`) were converted to `NULL` (100% of Cameron County block groups lacked GTFS transit coverage in the EPA National Walkability Index v3 release).

## License & Provenance

- **Producer:** US Environmental Protection Agency (EPA)
- **Upstream source:** [https://www.epa.gov/smartgrowth/smart-location-mapping](https://www.epa.gov/smartgrowth/smart-location-mapping)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
