# US Census ACS 5-Year Demographics, Income, Housing & Well-Being by Tract (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/census-acs5-cameron-2024/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Census Bureau American Community Survey (ACS) 5-year estimates for Cameron County Census tracts (via Esri Living Atlas official Census ACS boundary views), combining population, housing basics, median household income, child well-being/poverty context, and senior well-being indicators on tract polygons.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-acs5-cameron-2024/census-acs5-cameron-2024.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Object ID (source field `OBJECTID`). |
| `GEOID` | `VARCHAR` | 0.0% | Geographic Identifier - FIPS Code (source field `GEOID`). |
| `NAME` | `VARCHAR` | 0.0% | Tract Name (source field `NAME`). |
| `ALAND` | `INTEGER` | 0.0% | Area of Land (Square Meters) (source field `ALAND`). |
| `AWATER` | `INTEGER` | 0.0% | Area of Water (Square Meters) (source field `AWATER`). |
| `State` | `VARCHAR` | 0.0% | State Name (source field `State`). |
| `County` | `VARCHAR` | 0.0% | County Name (source field `County`). |
| `B01001_001E` | `INTEGER` | 0.0% | Total Population (source field `B01001_001E`). |
| `B01001_001M` | `INTEGER` | 0.0% | Total Population - Margin of Error (source field `B01001_001M`). |
| `B01001_calc_numLT18E` | `INTEGER` | 0.0% | Population Less Than 18 Years (source field `B01001_calc_numLT18E`). |
| `B01001_calc_numLT18M` | `INTEGER` | 0.0% | Population Less Than 18 Years - Margin of Error (source field `B01001_calc_numLT18M`). |
| `B01001_calc_pctLT18E` | `DOUBLE` | 1.65% | Percent of Population that is Less Than 18 Years (source field `B01001_calc_pctLT18E`). |
| `B01001_calc_pctLT18M` | `DOUBLE` | 1.65% | Percent of Population that is Less Than 18 Years - Margin of Error (source field `B01001_calc_pctLT18M`). |
| `B01001_calc_numGE65E` | `INTEGER` | 0.0% | Population 65 Years and Over (source field `B01001_calc_numGE65E`). |
| `B01001_calc_numGE65M` | `INTEGER` | 0.0% | Population 65 Years and Over - Margin of Error (source field `B01001_calc_numGE65M`). |
| `B01001_calc_pctGE65E` | `DOUBLE` | 1.65% | Percent of Population that is 65 Years and Over (source field `B01001_calc_pctGE65E`). |
| `B01001_calc_pctGE65M` | `DOUBLE` | 1.65% | Percent of Population that is 65 Years and Over - Margin of Error (source field `B01001_calc_pctGE65M`). |
| `B01001_calc_numDependE` | `INTEGER` | 0.0% | Population in Dependent Age Groups (under 18 and 65+) (source field `B01001_calc_numDependE`). |
| `B01001_calc_numDependM` | `INTEGER` | 0.0% | Population in Dependent Age Groups (under 18 and 65+) - Margin of Error (source field `B01001_calc_numDependM`). |
| `B01001_calc_pctDependE` | `DOUBLE` | 1.65% | Percent of Population in Dependent Age Groups (under 18 and 65+) (source field `B01001_calc_pctDependE`). |
| `B01001_calc_pctDependM` | `DOUBLE` | 1.65% | Percent of Population in Dependent Age Groups (under 18 and 65+) - Margin of Error (source field `B01001_calc_pctDependM`). |
| `B01002_001E` | `DOUBLE` | 1.65% | Median Age of Total Population (source field `B01002_001E`). |
| `B01002_001M` | `DOUBLE` | 1.65% | Median Age of Total Population - Margin of Error (source field `B01002_001M`). |
| `B03002_003E` | `INTEGER` | 0.0% | White alone, not Hispanic or Latino Population (source field `B03002_003E`). |
| `B03002_003M` | `INTEGER` | 0.0% | White alone, not Hispanic or Latino Population - Margin of Error (source field `B03002_003M`). |
| `B03002_004E` | `INTEGER` | 0.0% | Black or African American Alone, Not Hispanic or Latino Population (source field `B03002_004E`). |
| `B03002_004M` | `INTEGER` | 0.0% | Black or African American Alone, Not Hispanic or Latino Population - Margin of Error (source field `B03002_004M`). |
| `B03002_005E` | `INTEGER` | 0.0% | American Indian and Alaska Native Alone, Not Hispanic or Latino Population (source field `B03002_005E`). |
| `B03002_005M` | `INTEGER` | 0.0% | American Indian and Alaska Native Alone, Not Hispanic or Latino Population - Margin of Error (source field `B03002_005M`). |
| `B03002_006E` | `INTEGER` | 0.0% | Asian Alone, Not Hispanic or Latino Population (source field `B03002_006E`). |
| `B03002_006M` | `INTEGER` | 0.0% | Asian Alone, Not Hispanic or Latino Population - Margin of Error (source field `B03002_006M`). |
| `B03002_007E` | `INTEGER` | 0.0% | Native Hawaiian and Other Pacific Islander Alone, Not Hispanic or Latino Population (source field `B03002_007E`). |
| `B03002_007M` | `INTEGER` | 0.0% | Native Hawaiian and Other Pacific Islander Alone, Not Hispanic or Latino Population - Margin of Error (source field `B03002_007M`). |
| `B03002_008E` | `INTEGER` | 0.0% | Some Other Race Alone, Not Hispanic or Latino Population (source field `B03002_008E`). |
| `B03002_008M` | `INTEGER` | 0.0% | Some Other Race Alone, Not Hispanic or Latino Population - Margin of Error (source field `B03002_008M`). |
| `B03002_009E` | `INTEGER` | 0.0% | Two or More Races, Not Hispanic or Latino Population (source field `B03002_009E`). |
| `B03002_009M` | `INTEGER` | 0.0% | Two or More Races, Not Hispanic or Latino Population - Margin of Error (source field `B03002_009M`). |
| `B03002_012E` | `INTEGER` | 0.0% | Hispanic or Latino Population (source field `B03002_012E`). |
| `B03002_012M` | `INTEGER` | 0.0% | Hispanic or Latino Population - Margin of Error (source field `B03002_012M`). |
| `B03002_calc_pctNHWhiteE` | `DOUBLE` | 1.65% | Percent of Population that is White alone, not Hispanic or Latino (source field `B03002_calc_pctNHWhiteE`). |
| `B03002_calc_pctNHWhiteM` | `DOUBLE` | 1.65% | Percent of Population that is White alone, not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctNHWhiteM`). |
| `B03002_calc_pctBlackE` | `DOUBLE` | 1.65% | Percent of Population that is Black or African American Alone, Not Hispanic or Latino (source field `B03002_calc_pctBlackE`). |
| `B03002_calc_pctBlackM` | `DOUBLE` | 1.65% | Percent of Population that is Black or African American Alone, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctBlackM`). |
| `B03002_calc_pctAIANE` | `DOUBLE` | 1.65% | Percent of Population that is American Indian and Alaska Native Alone, Not Hispanic or Latino (source field `B03002_calc_pctAIANE`). |
| `B03002_calc_pctAIANM` | `DOUBLE` | 1.65% | Percent of Population that is American Indian and Alaska Native Alone, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctAIANM`). |
| `B03002_calc_pctAsianE` | `DOUBLE` | 1.65% | Percent of Population that is Asian Alone, Not Hispanic or Latino (source field `B03002_calc_pctAsianE`). |
| `B03002_calc_pctAsianM` | `DOUBLE` | 1.65% | Percent of Population that is Asian Alone, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctAsianM`). |
| `B03002_calc_pctNHOPIE` | `DOUBLE` | 1.65% | Percent of Population that is Native Hawaiian and Other Pacific Islander Alone, Not Hispanic or Latino (source field `B03002_calc_pctNHOPIE`). |
| `B03002_calc_pctNHOPIM` | `DOUBLE` | 1.65% | Percent of Population that is Native Hawaiian and Other Pacific Islander Alone, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctNHOPIM`). |
| `B03002_calc_pctOtherE` | `DOUBLE` | 1.65% | Percent of Population that is Some Other Race Alone, Not Hispanic or Latino (source field `B03002_calc_pctOtherE`). |
| `B03002_calc_pctOtherM` | `DOUBLE` | 1.65% | Percent of Population that is Some Other Race Alone, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pctOtherM`). |
| `B03002_calc_pct2OrMoreE` | `DOUBLE` | 1.65% | Percent of Population that is Two or More Races, Not Hispanic or Latino (source field `B03002_calc_pct2OrMoreE`). |
| `B03002_calc_pct2OrMoreM` | `DOUBLE` | 1.65% | Percent of Population that is Two or More Races, Not Hispanic or Latino - Margin of Error (source field `B03002_calc_pct2OrMoreM`). |
| `B03002_calc_pctHispLatE` | `DOUBLE` | 1.65% | Percent of Population that is Hispanic or Latino (source field `B03002_calc_pctHispLatE`). |
| `B03002_calc_pctHispLatM` | `DOUBLE` | 1.65% | Percent of Population that is Hispanic or Latino - Margin of Error (source field `B03002_calc_pctHispLatM`). |
| `B05011_001E` | `INTEGER` | 0.0% | Foreign-Born Population (source field `B05011_001E`). |
| `B05011_001M` | `INTEGER` | 0.0% | Foreign-Born Population - Margin of Error (source field `B05011_001M`). |
| `B05003_calc_pctFBE` | `DOUBLE` | 1.65% | Percent of Population that is Foreign Born (source field `B05003_calc_pctFBE`). |
| `B05003_calc_pctFBM` | `DOUBLE` | 1.65% | Percent of Population that is Foreign Born - Margin of Error (source field `B05003_calc_pctFBM`). |
| `B19049_001E` | `DOUBLE` | 2.48% | Median Household Income in past 12 months (inflation-adjusted dollars to last year of 5-year range) (source field `B19049_001E`). |
| `B19049_001M` | `DOUBLE` | 2.48% | Median Household Income in past 12 months (inflation-adjusted dollars to last year of 5-year range) - Margin of Error (source field `B19049_001M`). |
| `B25002_001E` | `INTEGER` | 0.0% | Total Housing Units (source field `B25002_001E`). |
| `B25002_001M` | `INTEGER` | 0.0% | Total Housing Units - Margin of Error (source field `B25002_001M`). |
| `B25002_002E` | `INTEGER` | 0.0% | Occupied Housing Units (source field `B25002_002E`). |
| `B25002_002M` | `INTEGER` | 0.0% | Occupied Housing Units - Margin of Error (source field `B25002_002M`). |
| `B25002_003E` | `INTEGER` | 0.0% | Vacant Housing Units (source field `B25002_003E`). |
| `B25002_003M` | `INTEGER` | 0.0% | Vacant Housing Units - Margin of Error (source field `B25002_003M`). |
| `B25003_001E` | `INTEGER` | 0.0% | Total Occupied Housing Units (source field `B25003_001E`). |
| `B25003_001M` | `INTEGER` | 0.0% | Total Occupied Housing Units - Margin of Error (source field `B25003_001M`). |
| `B25003_002E` | `INTEGER` | 0.0% | Owner-Occupied Housing Units (source field `B25003_002E`). |
| `B25003_002M` | `INTEGER` | 0.0% | Owner-Occupied Housing Units - Margin of Error (source field `B25003_002M`). |
| `B25003_003E` | `INTEGER` | 0.0% | Renter-Occupied Housing Units (source field `B25003_003E`). |
| `B25003_003M` | `INTEGER` | 0.0% | Renter-Occupied Housing Units - Margin of Error (source field `B25003_003M`). |
| `B25003_calc_pctOwnE` | `DOUBLE` | 1.65% | Homeownership Rate: Percent of Occupied Housing Units that are Owner-Occupied (source field `B25003_calc_pctOwnE`). |
| `B25003_calc_pctOwnM` | `DOUBLE` | 1.65% | Homeownership Rate: Percent of Occupied Housing Units that are Owner-Occupied - Margin of Error (source field `B25003_calc_pctOwnM`). |
| `B25058_001E` | `DOUBLE` | 11.57% | Median Contract Rent (Contract Rent for Renter-Occupied Housing Units Paying Cash Rent) (source field `B25058_001E`). |
| `B25058_001M` | `DOUBLE` | 11.57% | Median Contract Rent (Contract Rent for Renter-Occupied Housing Units Paying Cash Rent) - Margin of Error (source field `B25058_001M`). |
| `B25077_001E` | `DOUBLE` | 2.48% | Median Home Value (for Owner-Occupied Housing Units) (source field `B25077_001E`). |
| `B25077_001M` | `DOUBLE` | 2.48% | Median Home Value (for Owner-Occupied Housing Units) - Margin of Error (source field `B25077_001M`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Shape Area (source field `Shape__Area`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Length`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `B19049_002E` | `DOUBLE` | 91.74% | Median Household Income in past 12 months, Householder under 25 years (source field `B19049_002E`). |
| `B19049_002M` | `DOUBLE` | 91.74% | Median Household Income in past 12 months, Householder under 25 years - Margin of Error (source field `B19049_002M`). |
| `B19049_003E` | `DOUBLE` | 18.18% | Median Household Income in past 12 months, Householder 25 to 44 years (source field `B19049_003E`). |
| `B19049_003M` | `DOUBLE` | 18.18% | Median Household Income in past 12 months, Householder 25 to 44 years - Margin of Error (source field `B19049_003M`). |
| `B19049_004E` | `DOUBLE` | 12.4% | Median Household Income in past 12 months, Householder 45 to 64 years (source field `B19049_004E`). |
| `B19049_004M` | `DOUBLE` | 12.4% | Median Household Income in past 12 months, Householder 45 to 64 years - Margin of Error (source field `B19049_004M`). |
| `B19049_005E` | `DOUBLE` | 19.01% | Median Household Income in past 12 months, Householder 65 years and over (source field `B19049_005E`). |
| `B19049_005M` | `DOUBLE` | 19.01% | Median Household Income in past 12 months, Householder 65 years and over - Margin of Error (source field `B19049_005M`). |
| `B19013B_001E` | `DOUBLE` | 99.17% | Median Household Income in past 12 months, Black or African American Alone Householder (source field `B19013B_001E`). |
| `B19013B_001M` | `DOUBLE` | 99.17% | Median Household Income in past 12 months, Black or African American Alone Householder - Margin of Error (source field `B19013B_001M`). |
| `B19013D_001E` | `DOUBLE` | 97.52% | Median Household Income in past 12 months, Asian Alone Householder (source field `B19013D_001E`). |
| `B19013D_001M` | `DOUBLE` | 98.35% | Median Household Income in past 12 months, Asian Alone Householder - Margin of Error (source field `B19013D_001M`). |
| `B19013F_001E` | `DOUBLE` | 39.67% | Median Household Income in past 12 months, Some Other Race Alone Householder (source field `B19013F_001E`). |
| `B19013F_001M` | `DOUBLE` | 42.98% | Median Household Income in past 12 months, Some Other Race Alone Householder - Margin of Error (source field `B19013F_001M`). |
| `B19013G_001E` | `DOUBLE` | 11.57% | Median Household Income in past 12 months, Two or More Races Householder (source field `B19013G_001E`). |
| `B19013G_001M` | `DOUBLE` | 11.57% | Median Household Income in past 12 months, Two or More Races Householder - Margin of Error (source field `B19013G_001M`). |
| `B19013H_001E` | `DOUBLE` | 49.59% | Median Household Income in past 12 months, White alone, not Hispanic Householder (source field `B19013H_001E`). |
| `B19013H_001M` | `DOUBLE` | 49.59% | Median Household Income in past 12 months, White alone, not Hispanic Householder - Margin of Error (source field `B19013H_001M`). |
| `B19013I_001E` | `DOUBLE` | 4.13% | Median Household Income in past 12 months, Hispanic or Latino Householder (source field `B19013I_001E`). |
| `B19013I_001M` | `DOUBLE` | 4.13% | Median Household Income in past 12 months, Hispanic or Latino Householder - Margin of Error (source field `B19013I_001M`). |
| `B19053_001E` | `INTEGER` | 0.0% | Total Households (source field `B19053_001E`). |
| `B19053_001M` | `INTEGER` | 0.0% | Total Households - Margin of Error (source field `B19053_001M`). |
| `B19053_002E` | `INTEGER` | 0.0% | Households with any self-employment income in past 12 months (source field `B19053_002E`). |
| `B19053_002M` | `INTEGER` | 0.0% | Households with any self-employment income in past 12 months - Margin of Error (source field `B19053_002M`). |
| `B19053_003E` | `INTEGER` | 0.0% | Households with no self-employment income in past 12 months (source field `B19053_003E`). |
| `B19053_003M` | `INTEGER` | 0.0% | Households with no self-employment income in past 12 months - Margin of Error (source field `B19053_003M`). |
| `B19053_calc_pctSelfempE` | `DOUBLE` | 1.65% | Percent of households with any self-employment income (source field `B19053_calc_pctSelfempE`). |
| `B19053_calc_pctSelfempM` | `DOUBLE` | 1.65% | Percent of households with any self-employment income - Margin of Error (source field `B19053_calc_pctSelfempM`). |
| `B01001_003E` | `INTEGER` | 0.0% | Males Under 5 Years (source field `B01001_003E`). |
| `B01001_003M` | `INTEGER` | 0.0% | Males Under 5 Years - Margin of Error (source field `B01001_003M`). |
| `B01001_004E` | `INTEGER` | 0.0% | Males 5 to 9 Years (source field `B01001_004E`). |
| `B01001_004M` | `INTEGER` | 0.0% | Males 5 to 9 Years - Margin of Error (source field `B01001_004M`). |
| `B01001_005E` | `INTEGER` | 0.0% | Males 10 to 14 Years (source field `B01001_005E`). |
| `B01001_005M` | `INTEGER` | 0.0% | Males 10 to 14 Years - Margin of Error (source field `B01001_005M`). |
| `B01001_006E` | `INTEGER` | 0.0% | Males 15 to 17 Years (source field `B01001_006E`). |
| `B01001_006M` | `INTEGER` | 0.0% | Males 15 to 17 Years - Margin of Error (source field `B01001_006M`). |
| `B01001_007E` | `INTEGER` | 0.0% | Males 18 to 19 Years (source field `B01001_007E`). |
| `B01001_007M` | `INTEGER` | 0.0% | Males 18 to 19 Years - Margin of Error (source field `B01001_007M`). |
| `B01001_027E` | `INTEGER` | 0.0% | Females Under 5 Years (source field `B01001_027E`). |
| `B01001_027M` | `INTEGER` | 0.0% | Females Under 5 Years - Margin of Error (source field `B01001_027M`). |
| `B01001_028E` | `INTEGER` | 0.0% | Females 5 to 9 Years (source field `B01001_028E`). |
| `B01001_028M` | `INTEGER` | 0.0% | Females 5 to 9 Years - Margin of Error (source field `B01001_028M`). |
| `B01001_029E` | `INTEGER` | 0.0% | Females 10 to 14 Years (source field `B01001_029E`). |
| `B01001_029M` | `INTEGER` | 0.0% | Females 10 to 14 Years - Margin of Error (source field `B01001_029M`). |
| `B01001_030E` | `INTEGER` | 0.0% | Females 15 to 17 Years (source field `B01001_030E`). |
| `B01001_030M` | `INTEGER` | 0.0% | Females 15 to 17 Years - Margin of Error (source field `B01001_030M`). |
| `B01001_031E` | `INTEGER` | 0.0% | Females 18 to 19 Years (source field `B01001_031E`). |
| `B01001_031M` | `INTEGER` | 0.0% | Females 18 to 19 Years - Margin of Error (source field `B01001_031M`). |
| `B05009_calc_numChildImmFE` | `INTEGER` | 0.0% | Children in Immigrant Families (children who are foreign born or live with at least one parent who is foreign born) (source field `B05009_calc_numChildImmFE`). |
| `B05009_calc_numChildImmFM` | `INTEGER` | 0.0% | Children in Immigrant Families (children who are foreign born or live with at least one parent who is foreign born) - Margin of Error (source field `B05009_calc_numChildImmFM`). |
| `B05009_calc_pctChildImmFE` | `DOUBLE` | 2.48% | Percent of Children in Immigrant Families (children who are foreign born or live with at least one parent who is foreign born) (source field `B05009_calc_pctChildImmFE`). |
| `B05009_calc_pctChildImmFM` | `DOUBLE` | 2.48% | Percent of Children in Immigrant Families (children who are foreign born or live with at least one parent who is foreign born) - Margin of Error (source field `B05009_calc_pctChildImmFM`). |
| `B09001_002E` | `INTEGER` | 0.0% | Total Population Under 18 in Households (source field `B09001_002E`). |
| `B09001_002M` | `INTEGER` | 0.0% | Total Population Under 18 in Households - Margin of Error (source field `B09001_002M`). |
| `B10002_002E` | `INTEGER` | 0.0% | Grandchildren Under 18 Living with Grandparent Householder whose Grandparent Householder is Responsible for Them (source field `B10002_002E`). |
| `B10002_002M` | `INTEGER` | 0.0% | Grandchildren Under 18 Living with Grandparent Householder whose Grandparent Householder is Responsible for Them - Margin of Error (source field `B10002_002M`). |
| `B10002_calc_pctCCGE` | `DOUBLE` | 2.48% | Percent of Children who are in the Care of Grandparents (source field `B10002_calc_pctCCGE`). |
| `B10002_calc_pctCCGM` | `DOUBLE` | 2.48% | Percent of Children who are in the Care of Grandparents - Margin of Error (source field `B10002_calc_pctCCGM`). |
| `B13016_003E` | `INTEGER` | 0.0% | Women 15 to 19 years old who had a birth in the past 12 months (source field `B13016_003E`). |
| `B13016_003M` | `INTEGER` | 0.0% | Women 15 to 19 years old who had a birth in the past 12 months - Margin of Error (source field `B13016_003M`). |
| `B13016_calc_num15to19E` | `INTEGER` | 0.0% | Women 15 to 19 (source field `B13016_calc_num15to19E`). |
| `B13016_calc_num15to19M` | `INTEGER` | 0.0% | Women 15 to 19 - Margin of Error (source field `B13016_calc_num15to19M`). |
| `B13016_calc_pct15to19E` | `DOUBLE` | 3.31% | Percent of women 15 to 19 who had a birth in the past 12 months (source field `B13016_calc_pct15to19E`). |
| `B13016_calc_pct15to19M` | `DOUBLE` | 3.31% | Percent of women 15 to 19 who had a birth in the past 12 months - Margin of Error (source field `B13016_calc_pct15to19M`). |
| `B14005_001E` | `INTEGER` | 0.0% | Total Population 16 to 19 Years (source field `B14005_001E`). |
| `B14005_001M` | `INTEGER` | 0.0% | Total Population 16 to 19 Years - Margin of Error (source field `B14005_001M`). |
| `B14005_002E` | `INTEGER` | 0.0% | Male Population 16 to 19 Years (source field `B14005_002E`). |
| `B14005_002M` | `INTEGER` | 0.0% | Male Population 16 to 19 Years - Margin of Error (source field `B14005_002M`). |
| `B14005_calc_numFYdcE` | `INTEGER` | 0.0% | Female Disconnected Youth 16 to 19 Years (not in school & not in labor force) (source field `B14005_calc_numFYdcE`). |
| `B14005_calc_numFYdcM` | `INTEGER` | 0.0% | Female Disconnected Youth 16 to 19 Years (not in school & not in labor force) - Margin of Error (source field `B14005_calc_numFYdcM`). |
| `B14005_calc_numFYempE` | `INTEGER` | 0.0% | Female Youth 16 to 19 Years who are Employed (source field `B14005_calc_numFYempE`). |
| `B14005_calc_numFYempM` | `INTEGER` | 0.0% | Female Youth 16 to 19 Years who are Employed - Margin of Error (source field `B14005_calc_numFYempM`). |
| `B14005_calc_numMYdcE` | `INTEGER` | 0.0% | Male Disconnected Youth 16 to 19 Years (not in school & not in labor force) (source field `B14005_calc_numMYdcE`). |
| `B14005_calc_numMYdcM` | `INTEGER` | 0.0% | Male Disconnected Youth 16 to 19 Years (not in school & not in labor force) - Margin of Error (source field `B14005_calc_numMYdcM`). |
| `B14005_calc_numMYempE` | `INTEGER` | 0.0% | Male Youth 16 to 19 Years who are Employed (source field `B14005_calc_numMYempE`). |
| `B14005_calc_numMYempM` | `INTEGER` | 0.0% | Male Youth 16 to 19 Years who are Employed - Margin of Error (source field `B14005_calc_numMYempM`). |
| `B14005_calc_numTYdcE` | `INTEGER` | 0.0% | Disconnected Youth 16 to 19 Years (not in school & not in labor force) (source field `B14005_calc_numTYdcE`). |
| `B14005_calc_numTYdcM` | `INTEGER` | 0.0% | Disconnected Youth 16 to 19 Years (not in school & not in labor force) - Margin of Error (source field `B14005_calc_numTYdcM`). |
| `B14005_calc_numTYempE` | `INTEGER` | 0.0% | Employed Youth 16 to 19 Years (source field `B14005_calc_numTYempE`). |
| `B14005_calc_numTYempM` | `INTEGER` | 0.0% | Employed Youth 16 to 19 Years - Margin of Error (source field `B14005_calc_numTYempM`). |
| `B14005_calc_pctFYdcE` | `DOUBLE` | 4.96% | Percent of Female Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) (source field `B14005_calc_pctFYdcE`). |
| `B14005_calc_pctFYdcM` | `DOUBLE` | 4.96% | Percent of Female Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) - Margin of Error (source field `B14005_calc_pctFYdcM`). |
| `B14005_calc_pctFYempE` | `DOUBLE` | 4.96% | Percent of Female Youth 16 to 19 Years who are Employed (source field `B14005_calc_pctFYempE`). |
| `B14005_calc_pctFYempM` | `DOUBLE` | 4.96% | Percent of Female Youth 16 to 19 Years who are Employed - Margin of Error (source field `B14005_calc_pctFYempM`). |
| `B14005_calc_pctMYdcE` | `DOUBLE` | 4.13% | Percent of Male Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) (source field `B14005_calc_pctMYdcE`). |
| `B14005_calc_pctMYdcM` | `DOUBLE` | 4.13% | Percent of Male Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) - Margin of Error (source field `B14005_calc_pctMYdcM`). |
| `B14005_calc_pctMYempE` | `DOUBLE` | 4.13% | Percent of Male Youth 16 to 19 Years who are Employed (source field `B14005_calc_pctMYempE`). |
| `B14005_calc_pctMYempM` | `DOUBLE` | 4.13% | Percent of Male Youth 16 to 19 Years who are Employed - Margin of Error (source field `B14005_calc_pctMYempM`). |
| `B14005_calc_pctTYdcE` | `DOUBLE` | 2.48% | Percent of Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) (source field `B14005_calc_pctTYdcE`). |
| `B14005_calc_pctTYdcM` | `DOUBLE` | 2.48% | Percent of Youth 16 to 19 Years who are Disconnected (not in school & not in labor force) - Margin of Error (source field `B14005_calc_pctTYdcM`). |
| `B14005_calc_pctTYempE` | `DOUBLE` | 2.48% | Percent of Youth 16 to 19 Years who are Employed (source field `B14005_calc_pctTYempE`). |
| `B14005_calc_pctTYempM` | `DOUBLE` | 2.48% | Percent of Youth 16 to 19 Years who are Employed - Margin of Error (source field `B14005_calc_pctTYempM`). |
| `B16003_002E` | `INTEGER` | 0.0% | Population 5 to 17 years in limited English households (source field `B16003_002E`). |
| `B16003_002M` | `INTEGER` | 0.0% | Population 5 to 17 years in limited English households - Margin of Error (source field `B16003_002M`). |
| `B16003_calc_pctLE17LEHE` | `DOUBLE` | 2.48% | Percent of children 5 to 17 years in limited English households (source field `B16003_calc_pctLE17LEHE`). |
| `B16003_calc_pctLE17LEHM` | `DOUBLE` | 2.48% | Percent of children 5 to 17 years in limited English households - Margin of Error (source field `B16003_calc_pctLE17LEHM`). |
| `B17020_calc_numChildPovE` | `INTEGER` | 0.0% | Child Population (under 18 years) whose income in the past 12 months is below poverty level (source field `B17020_calc_numChildPovE`). |
| `B17020_calc_numChildPovM` | `INTEGER` | 0.0% | Child Population (under 18 years) whose income in the past 12 months is below poverty level - Margin of Error (source field `B17020_calc_numChildPovM`). |
| `B17020_calc_numTotChildE` | `INTEGER` | 0.0% | Child Population (under 18 years) for whom Poverty Status is Determined (source field `B17020_calc_numTotChildE`). |
| `B17020_calc_numTotChildM` | `INTEGER` | 0.0% | Child Population (under 18 years) for whom Poverty Status is Determined - Margin of Error (source field `B17020_calc_numTotChildM`). |
| `B17020_calc_pctChildPovE` | `DOUBLE` | 2.48% | Percent of Children (under 18 years) whose income in the past 12 months is below poverty level (source field `B17020_calc_pctChildPovE`). |
| `B17020_calc_pctChildPovM` | `DOUBLE` | 2.48% | Percent of Children (under 18 years) whose income in the past 12 months is below poverty level - Margin of Error (source field `B17020_calc_pctChildPovM`). |
| `B23008_calc_numAllInLFE` | `INTEGER` | 0.0% | Children with All Available Parents in Labor Force (source field `B23008_calc_numAllInLFE`). |
| `B23008_calc_numAllInLFM` | `INTEGER` | 0.0% | Children with All Available Parents in Labor Force - Margin of Error (source field `B23008_calc_numAllInLFM`). |
| `B23008_calc_pctAllInLFE` | `DOUBLE` | 2.48% | Percent of Children with All Available Parents in Labor Force (source field `B23008_calc_pctAllInLFE`). |
| `B23008_calc_pctAllInLFM` | `DOUBLE` | 2.48% | Percent of Children with All Available Parents in Labor Force - Margin of Error (source field `B23008_calc_pctAllInLFM`). |
| `B23008_calc_numNoneInLFE` | `INTEGER` | 0.0% | Children with No Available Parent in Labor Force (source field `B23008_calc_numNoneInLFE`). |
| `B23008_calc_numNoneInLFM` | `INTEGER` | 0.0% | Children with No Available Parent in Labor Force - Margin of Error (source field `B23008_calc_numNoneInLFM`). |
| `B23008_calc_pctNoneInLFE` | `DOUBLE` | 2.48% | Percent of Children with No Available Parent in Labor Force (source field `B23008_calc_pctNoneInLFE`). |
| `B23008_calc_pctNoneInLFM` | `DOUBLE` | 2.48% | Percent of Children with No Available Parent in Labor Force - Margin of Error (source field `B23008_calc_pctNoneInLFM`). |
| `B27010_017E` | `INTEGER` | 0.0% | Population Under 19 Years with no health insurance coverage (source field `B27010_017E`). |
| `B27010_017M` | `INTEGER` | 0.0% | Population Under 19 Years with no health insurance coverage - Margin of Error (source field `B27010_017M`). |
| `B27010_calc_pctNoInsLT19E` | `DOUBLE` | 2.48% | Percent of Population Under 19 with No Health Insurance Coverage (source field `B27010_calc_pctNoInsLT19E`). |
| `B27010_calc_pctNoInsLT19M` | `DOUBLE` | 2.48% | Percent of Population Under 19 with No Health Insurance Coverage - Margin of Error (source field `B27010_calc_pctNoInsLT19M`). |
| `B28005_007E` | `INTEGER` | 0.0% | Population Under 18 Years in Households that Have No Computer (source field `B28005_007E`). |
| `B28005_007M` | `INTEGER` | 0.0% | Population Under 18 Years in Households that Have No Computer - Margin of Error (source field `B28005_007M`). |
| `B28005_calc_numNoBBLT18E` | `INTEGER` | 0.0% | Population Under 18 Years in Households with No Broadband Internet Subscription (source field `B28005_calc_numNoBBLT18E`). |
| `B28005_calc_numNoBBLT18M` | `INTEGER` | 0.0% | Population Under 18 Years in Households with No Broadband Internet Subscription - Margin of Error (source field `B28005_calc_numNoBBLT18M`). |
| `B28005_calc_pctNoBBLT18E` | `DOUBLE` | 2.48% | Percent of Population Under 18 Years in Households with No Broadband Internet Subscription (source field `B28005_calc_pctNoBBLT18E`). |
| `B28005_calc_pctNoBBLT18M` | `DOUBLE` | 2.48% | Percent of Population Under 18 Years in Households with No Broadband Internet Subscription - Margin of Error (source field `B28005_calc_pctNoBBLT18M`). |
| `B28005_calc_pctNoCompLT18E` | `DOUBLE` | 2.48% | Percent of Population Under 18 in Households with No Computer (source field `B28005_calc_pctNoCompLT18E`). |
| `B28005_calc_pctNoCompLT18M` | `DOUBLE` | 2.48% | Percent of Population Under 18 in Households with No Computer - Margin of Error (source field `B28005_calc_pctNoCompLT18M`). |
| `B09005_001E` | `INTEGER` | 0.0% | Population Under 18 Years in Households (excluding Householders, Spouses, and Unmarried Partners) (source field `B09005_001E`). |
| `B09005_001M` | `INTEGER` | 0.0% | Population Under 18 Years in Households (excluding Householders, Spouses, and Unmarried Partners) - Margin of Error (source field `B09005_001M`). |
| `B09005_002E` | `INTEGER` | 0.0% | Population Under 18 Years in Married-Couple Households (source field `B09005_002E`). |
| `B09005_002M` | `INTEGER` | 0.0% | Population Under 18 Years in Married-Couple Households - Margin of Error (source field `B09005_002M`). |
| `B09005_003E` | `INTEGER` | 0.0% | Population Under 18 Years in Cohabiting Couple Households (source field `B09005_003E`). |
| `B09005_003M` | `INTEGER` | 0.0% | Population Under 18 Years in Cohabiting Couple Households - Margin of Error (source field `B09005_003M`). |
| `B09005_004E` | `INTEGER` | 0.0% | Population Under 18 Years in Male Householder, No Spouse/Partner Present Households (source field `B09005_004E`). |
| `B09005_004M` | `INTEGER` | 0.0% | Population Under 18 Years in Male Householder, No Spouse/Partner Present Households - Margin of Error (source field `B09005_004M`). |
| `B09005_005E` | `INTEGER` | 0.0% | Population Under 18 Years in Female Householder, No Spouse/Partner Present Households (source field `B09005_005E`). |
| `B09005_005M` | `INTEGER` | 0.0% | Population Under 18 Years in Female Householder, No Spouse/Partner Present Households - Margin of Error (source field `B09005_005M`). |
| `B09005_calc_pctMCHE` | `DOUBLE` | 2.48% | Percent of Children in Married-Couple Households (source field `B09005_calc_pctMCHE`). |
| `B09005_calc_pctMCHM` | `DOUBLE` | 2.48% | Percent of Children in Married-Couple Households - Margin of Error (source field `B09005_calc_pctMCHM`). |
| `B09005_calc_pctCCHE` | `DOUBLE` | 2.48% | Percent of Children in Cohabiting Couple Households (source field `B09005_calc_pctCCHE`). |
| `B09005_calc_pctCCHM` | `DOUBLE` | 2.48% | Percent of Children in Cohabiting Couple Households - Margin of Error (source field `B09005_calc_pctCCHM`). |
| `B09005_calc_pctMHHE` | `DOUBLE` | 2.48% | Percent of Children in Male Householder, No Spouse/Partner Present Households (source field `B09005_calc_pctMHHE`). |
| `B09005_calc_pctMHHM` | `DOUBLE` | 2.48% | Percent of Children in Male Householder, No Spouse/Partner Present Households - Margin of Error (source field `B09005_calc_pctMHHM`). |
| `B09005_calc_pctFHHE` | `DOUBLE` | 2.48% | Percent of Children in Female Householder, No Spouse/Partner Present Households (source field `B09005_calc_pctFHHE`). |
| `B09005_calc_pctFHHM` | `DOUBLE` | 2.48% | Percent of Children in Female Householder, No Spouse/Partner Present Households - Margin of Error (source field `B09005_calc_pctFHHM`). |
| `B01001_019E` | `INTEGER` | 0.0% | Males 62 to 64 Years (source field `B01001_019E`). |
| `B01001_019M` | `INTEGER` | 0.0% | Males 62 to 64 Years - Margin of Error (source field `B01001_019M`). |
| `B01001_020E` | `INTEGER` | 0.0% | Males 65 and 66 Years (source field `B01001_020E`). |
| `B01001_020M` | `INTEGER` | 0.0% | Males 65 and 66 Years - Margin of Error (source field `B01001_020M`). |
| `B01001_021E` | `INTEGER` | 0.0% | Males 67 to 69 Years (source field `B01001_021E`). |
| `B01001_021M` | `INTEGER` | 0.0% | Males 67 to 69 Years - Margin of Error (source field `B01001_021M`). |
| `B01001_022E` | `INTEGER` | 0.0% | Males 70 to 74 Years (source field `B01001_022E`). |
| `B01001_022M` | `INTEGER` | 0.0% | Males 70 to 74 Years - Margin of Error (source field `B01001_022M`). |
| `B01001_023E` | `INTEGER` | 0.0% | Males 75 to 79 Years (source field `B01001_023E`). |
| `B01001_023M` | `INTEGER` | 0.0% | Males 75 to 79 Years - Margin of Error (source field `B01001_023M`). |
| `B01001_024E` | `INTEGER` | 0.0% | Males 80 to 84 Years (source field `B01001_024E`). |
| `B01001_024M` | `INTEGER` | 0.0% | Males 80 to 84 Years - Margin of Error (source field `B01001_024M`). |
| `B01001_025E` | `INTEGER` | 0.0% | Males 85 Years and Over (source field `B01001_025E`). |
| `B01001_025M` | `INTEGER` | 0.0% | Males 85 Years and Over - Margin of Error (source field `B01001_025M`). |
| `B01001_043E` | `INTEGER` | 0.0% | Females 62 to 64 Years (source field `B01001_043E`). |
| `B01001_043M` | `INTEGER` | 0.0% | Females 62 to 64 Years - Margin of Error (source field `B01001_043M`). |
| `B01001_044E` | `INTEGER` | 0.0% | Females 65 and 66 Years (source field `B01001_044E`). |
| `B01001_044M` | `INTEGER` | 0.0% | Females 65 and 66 Years - Margin of Error (source field `B01001_044M`). |
| `B01001_045E` | `INTEGER` | 0.0% | Females 67 to 69 Years (source field `B01001_045E`). |
| `B01001_045M` | `INTEGER` | 0.0% | Females 67 to 69 Years - Margin of Error (source field `B01001_045M`). |
| `B01001_046E` | `INTEGER` | 0.0% | Females 70 to 74 Years (source field `B01001_046E`). |
| `B01001_046M` | `INTEGER` | 0.0% | Females 70 to 74 Years - Margin of Error (source field `B01001_046M`). |
| `B01001_047E` | `INTEGER` | 0.0% | Females 75 to 79 Years (source field `B01001_047E`). |
| `B01001_047M` | `INTEGER` | 0.0% | Females 75 to 79 Years - Margin of Error (source field `B01001_047M`). |
| `B01001_048E` | `INTEGER` | 0.0% | Females 80 to 84 Years (source field `B01001_048E`). |
| `B01001_048M` | `INTEGER` | 0.0% | Females 80 to 84 Years - Margin of Error (source field `B01001_048M`). |
| `B01001_049E` | `INTEGER` | 0.0% | Females 85 Years and Over (source field `B01001_049E`). |
| `B01001_049M` | `INTEGER` | 0.0% | Females 85 Years and Over - Margin of Error (source field `B01001_049M`). |
| `B09021_022E` | `INTEGER` | 0.0% | Total Population 65 Years and Over in Households (source field `B09021_022E`). |
| `B09021_022M` | `INTEGER` | 0.0% | Total Population 65 Years and Over in Households - Margin of Error (source field `B09021_022M`). |
| `B09021_023E` | `INTEGER` | 0.0% | Population 65 Years and Over who Lives Alone (source field `B09021_023E`). |
| `B09021_023M` | `INTEGER` | 0.0% | Population 65 Years and Over who Lives Alone - Margin of Error (source field `B09021_023M`). |
| `B09021_calc_pctLAGE65E` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over who Lives Alone (source field `B09021_calc_pctLAGE65E`). |
| `B09021_calc_pctLAGE65M` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over who Lives Alone - Margin of Error (source field `B09021_calc_pctLAGE65M`). |
| `B17020_calc_numSenPovE` | `INTEGER` | 0.0% | Senior Population (60 years and over) whose income in the past 12 months is below poverty level (source field `B17020_calc_numSenPovE`). |
| `B17020_calc_numSenPovM` | `INTEGER` | 0.0% | Senior Population (60 years and over) whose income in the past 12 months is below poverty level - Margin of Error (source field `B17020_calc_numSenPovM`). |
| `B17020_calc_numTotSenE` | `INTEGER` | 0.0% | Senior Population (60 years and over) for Whom Poverty Status is Determined (source field `B17020_calc_numTotSenE`). |
| `B17020_calc_numTotSenM` | `INTEGER` | 0.0% | Senior Population (60 years and over) for Whom Poverty Status is Determined - Margin of Error (source field `B17020_calc_numTotSenM`). |
| `B17020_calc_pctSenPovE` | `DOUBLE` | 1.65% | Percent of Seniors (60 years and over) whose income in the past 12 months is below poverty level (source field `B17020_calc_pctSenPovE`). |
| `B17020_calc_pctSenPovM` | `DOUBLE` | 1.65% | Percent of Seniors (60 years and over) whose income in the past 12 months is below poverty level - Margin of Error (source field `B17020_calc_pctSenPovM`). |
| `B18101_calc_numEldDE` | `INTEGER` | 0.0% | Population 65 Years and Over with a Disability (source field `B18101_calc_numEldDE`). |
| `B18101_calc_numEldDM` | `INTEGER` | 0.0% | Population 65 Years and Over with a Disability - Margin of Error (source field `B18101_calc_numEldDM`). |
| `B18101_calc_numTotEldE` | `INTEGER` | 0.0% | Population 65 Years and Over (Civilian Noninstitutionalized) (source field `B18101_calc_numTotEldE`). |
| `B18101_calc_numTotEldM` | `INTEGER` | 0.0% | Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `B18101_calc_numTotEldM`). |
| `B18101_calc_pctEldDE` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over with a Disability (source field `B18101_calc_pctEldDE`). |
| `B18101_calc_pctEldDM` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over with a Disability - Margin of Error (source field `B18101_calc_pctEldDM`). |
| `B23027_027E` | `INTEGER` | 0.0% | Population age 65 to 69 years (source field `B23027_027E`). |
| `B23027_027M` | `INTEGER` | 0.0% | Population age 65 to 69 years  - Margin of Error (source field `B23027_027M`). |
| `B23027_028E` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months (source field `B23027_028E`). |
| `B23027_028M` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months - Margin of Error (source field `B23027_028M`). |
| `B23027_029E` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months, full-time, year-round (source field `B23027_029E`). |
| `B23027_029M` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months, full-time, year-round - Margin of Error (source field `B23027_029M`). |
| `B23027_030E` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months, less than full-time, year-round (source field `B23027_030E`). |
| `B23027_030M` | `INTEGER` | 0.0% | Population age 65 to 69 years who worked in the past 12 months, less than full-time, year-round - Margin of Error (source field `B23027_030M`). |
| `B23027_032E` | `INTEGER` | 0.0% | Population age 70 years and over (source field `B23027_032E`). |
| `B23027_032M` | `INTEGER` | 0.0% | Population age 70 years and over  - Margin of Error (source field `B23027_032M`). |
| `B23027_033E` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months (source field `B23027_033E`). |
| `B23027_033M` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months - Margin of Error (source field `B23027_033M`). |
| `B23027_034E` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months, full-time, year-round (source field `B23027_034E`). |
| `B23027_034M` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months, full-time, year-round - Margin of Error (source field `B23027_034M`). |
| `B23027_035E` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months, less than full-time, year-round (source field `B23027_035E`). |
| `B23027_035M` | `INTEGER` | 0.0% | Population age 70 years and over who worked in the past 12 months, less than full-time, year-round - Margin of Error (source field `B23027_035M`). |
| `B23027_calc_numEmpGE65E` | `INTEGER` | 0.0% | Population age 65 years and over who has worked in the past 12 months (source field `B23027_calc_numEmpGE65E`). |
| `B23027_calc_numEmpGE65M` | `INTEGER` | 0.0% | Population age 65 years and over who has worked in the past 12 months - Margin of Error (source field `B23027_calc_numEmpGE65M`). |
| `B23027_calc_pctEmp6569E` | `DOUBLE` | 3.31% | Percent of population age 65 to 69 years who worked in the past 12 months (source field `B23027_calc_pctEmp6569E`). |
| `B23027_calc_pctEmp6569M` | `DOUBLE` | 3.31% | Percent of population age 65 to 69 years who worked in the past 12 months - Margin of Error (source field `B23027_calc_pctEmp6569M`). |
| `B23027_calc_pctEmpGE65E` | `DOUBLE` | 1.65% | Percent of population age 65 years and over who has worked in the past 12 months (source field `B23027_calc_pctEmpGE65E`). |
| `B23027_calc_pctEmpGE65M` | `DOUBLE` | 1.65% | Percent of population age 65 years and over who has worked in the past 12 months - Margin of Error (source field `B23027_calc_pctEmpGE65M`). |
| `B23027_calc_pctEmpGE70E` | `DOUBLE` | 1.65% | Percent of population age 70 years and over who worked in the past 12 months (source field `B23027_calc_pctEmpGE70E`). |
| `B23027_calc_pctEmpGE70M` | `DOUBLE` | 1.65% | Percent of population age 70 years and over who worked in the past 12 months - Margin of Error (source field `B23027_calc_pctEmpGE70M`). |
| `B25072_023E` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over (source field `B25072_023E`). |
| `B25072_023M` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over - Margin of Error (source field `B25072_023M`). |
| `B25072_027E` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over for whom gross rent (contract rent plus tenant-paid utilities) is 30.0 to 34.9 percent of household income (source field `B25072_027E`). |
| `B25072_027M` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over for whom gross rent (contract rent plus tenant-paid utilities) is 30.0 to 34.9 percent of household income - Margin of Error (source field `B25072_027M`). |
| `B25072_028E` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over for whom gross rent (contract rent plus tenant-paid utilities) is 35.0 percent or more of household income (source field `B25072_028E`). |
| `B25072_028M` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over for whom gross rent (contract rent plus tenant-paid utilities) is 35.0 percent or more of household income - Margin of Error (source field `B25072_028M`). |
| `B25072_calc_numGE30pctGE65E` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over who spend at least 30 percent of their income on gross rent (contract rent plus tenant-paid utilities) (source field `B25072_calc_numGE30pctGE65E`). |
| `B25072_calc_numGE30pctGE65M` | `INTEGER` | 0.0% | Renter households whose householder is 65 years and over who spend at least 30 percent of their income on gross rent (contract rent plus tenant-paid utilities) - Margin of Error (source field `B25072_calc_numGE30pctGE65M`). |
| `B25072_calc_pctGE30pctGE65E` | `DOUBLE` | 14.88% | Percent of renter households whose householder is 65 years and over who spend at least 30 percent of their income on gross rent (contract rent plus tenant-paid utilities) (source field `B25072_calc_pctGE30pctGE65E`). |
| `B25072_calc_pctGE30pctGE65M` | `DOUBLE` | 14.88% | Percent of renter households whose householder is 65 years and over who spend at least 30 percent of their income on gross rent (contract rent plus tenant-paid utilities) - Margin of Error (source field `B25072_calc_pctGE30pctGE65M`). |
| `B25093_023E` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over (source field `B25093_023E`). |
| `B25093_023M` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over - Margin of Error (source field `B25093_023M`). |
| `B25093_027E` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over whose monthly owner costs are 30.0 to 34.9 percent of household income (source field `B25093_027E`). |
| `B25093_027M` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over whose monthly owner costs are 30.0 to 34.9 percent of household income - Margin of Error (source field `B25093_027M`). |
| `B25093_028E` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over whose monthly owner costs are 35.0 percent or more of household income (source field `B25093_028E`). |
| `B25093_028M` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over whose monthly owner costs are 35.0 percent or more of household income - Margin of Error (source field `B25093_028M`). |
| `B25093_calc_numGE30pctGE65E` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over who spend at least 30 percent of their income on monthly owner costs (source field `B25093_calc_numGE30pctGE65E`). |
| `B25093_calc_numGE30pctGE65M` | `INTEGER` | 0.0% | Owner households whose householder is 65 years and over who spend at least 30 percent of their income on monthly owner costs - Margin of Error (source field `B25093_calc_numGE30pctGE65M`). |
| `B25093_calc_pctGE30pctGE65E` | `DOUBLE` | 1.65% | Percent of owner households whose householder is 65 years and over who spend at least 30 percent of their income on monthly owner costs (source field `B25093_calc_pctGE30pctGE65E`). |
| `B25093_calc_pctGE30pctGE65M` | `DOUBLE` | 1.65% | Percent of owner households whose householder is 65 years and over who spend at least 30 percent of their income on monthly owner costs - Margin of Error (source field `B25093_calc_pctGE30pctGE65M`). |
| `B27010_066E` | `INTEGER` | 0.0% | Population 65 years and over with no health insurance coverage (source field `B27010_066E`). |
| `B27010_066M` | `INTEGER` | 0.0% | Population 65 years and over with no health insurance coverage - Margin of Error (source field `B27010_066M`). |
| `B27010_calc_pctNoInsGE65E` | `DOUBLE` | 1.65% | Percent of Population 65 and over with No Health Insurance Coverage (source field `B27010_calc_pctNoInsGE65E`). |
| `B27010_calc_pctNoInsGE65M` | `DOUBLE` | 1.65% | Percent of Population 65 and over with No Health Insurance Coverage - Margin of Error (source field `B27010_calc_pctNoInsGE65M`). |
| `B28005_019E` | `INTEGER` | 0.0% | Population 65 Years and Over in Households with No Computer (source field `B28005_019E`). |
| `B28005_019M` | `INTEGER` | 0.0% | Population 65 Years and Over in Households with No Computer - Margin of Error (source field `B28005_019M`). |
| `B28005_calc_numNoBBGE65E` | `INTEGER` | 0.0% | Population 65 Years and Over in Households with No Broadband Internet Subscription (source field `B28005_calc_numNoBBGE65E`). |
| `B28005_calc_numNoBBGE65M` | `INTEGER` | 0.0% | Population 65 Years and Over in Households with No Broadband Internet Subscription - Margin of Error (source field `B28005_calc_numNoBBGE65M`). |
| `B28005_calc_pctNoBBGE65E` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over in Households with No Broadband Internet Subscription (source field `B28005_calc_pctNoBBGE65E`). |
| `B28005_calc_pctNoBBGE65M` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over in Households with No Broadband Internet Subscription - Margin of Error (source field `B28005_calc_pctNoBBGE65M`). |
| `B28005_calc_pctNoCompGE65E` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over in Households with No Computer (source field `B28005_calc_pctNoCompGE65E`). |
| `B28005_calc_pctNoCompGE65M` | `DOUBLE` | 1.65% | Percent of Population 65 Years and Over in Households with No Computer - Margin of Error (source field `B28005_calc_pctNoCompGE65M`). |
| `C27001B_008E` | `INTEGER` | 0.0% | Black or African American Alone Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001B_008E`). |
| `C27001B_008M` | `INTEGER` | 0.0% | Black or African American Alone Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001B_008M`). |
| `C27001C_008E` | `INTEGER` | 0.0% | American Indian and Alaska Native Alone Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001C_008E`). |
| `C27001C_008M` | `INTEGER` | 0.0% | American Indian and Alaska Native Alone Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001C_008M`). |
| `C27001D_008E` | `INTEGER` | 0.0% | Asian Alone Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001D_008E`). |
| `C27001D_008M` | `INTEGER` | 0.0% | Asian Alone Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001D_008M`). |
| `C27001E_008E` | `INTEGER` | 0.0% | Native Hawaiian and Other Pacific Islander Alone Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001E_008E`). |
| `C27001E_008M` | `INTEGER` | 0.0% | Native Hawaiian and Other Pacific Islander Alone Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001E_008M`). |
| `C27001F_008E` | `INTEGER` | 0.0% | Some Other Race Alone Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001F_008E`). |
| `C27001F_008M` | `INTEGER` | 0.0% | Some Other Race Alone Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001F_008M`). |
| `C27001G_008E` | `INTEGER` | 0.0% | Two or More Races Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001G_008E`). |
| `C27001G_008M` | `INTEGER` | 0.0% | Two or More Races Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001G_008M`). |
| `C27001H_008E` | `INTEGER` | 0.0% | White alone, not Hispanic or Latino Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001H_008E`). |
| `C27001H_008M` | `INTEGER` | 0.0% | White alone, not Hispanic or Latino Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001H_008M`). |
| `C27001I_008E` | `INTEGER` | 0.0% | Hispanic or Latino Population 65 Years and Over (Civilian Noninstitutionalized) (source field `C27001I_008E`). |
| `C27001I_008M` | `INTEGER` | 0.0% | Hispanic or Latino Population 65 Years and Over (Civilian Noninstitutionalized) - Margin of Error (source field `C27001I_008M`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Covers 121 of 122 Cameron County 2020 Census tracts (open-water tract `48061990000` excluded; 2 zero-population special tracts `48061980001`/`48061980100` included; total population 426,120). All Census negative sentinels (`-666666666`, `-999999999`) are converted to SQL `NULL`.
- Dropped 4 100%-suppressed race-specific median household income columns (`B19013C_001E/M` AIAN, `B19013E_001E/M` NHPI). Minority median income tables (`B19013B` 120/121 null, `B19013D` 118/121 null) remain heavily suppressed upstream, and tract-level margins of error (`*M` columns) can exceed 50% of estimates; evaluate reliability via `CV = (MOE / 1.645) / Estimate`.

## License & Provenance

- **Producer:** US Census Bureau (via Esri Living Atlas)
- **Upstream source:** [https://www.census.gov/programs-surveys/acs](https://www.census.gov/programs-surveys/acs)
- **License:** `other` ([Terms of Use](https://www.esri.com/en-us/legal/terms/full-master-agreement))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
