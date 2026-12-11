# HRSA Health Professional Shortage Areas — Primary, Mental & Dental (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/hrsa-cameron-hpsa/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Health Resources & Services Administration (HRSA) Health Professional Shortage Area (HPSA) designations for primary care, mental health, and dental health across Cameron County, Texas, with HPSA scores, shortage population estimates, and designation status.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-hpsa/hrsa-cameron-hpsa.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `HPSA Name` | `VARCHAR` | 0.0% | Source attribute `HPSA Name` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA ID` | `VARCHAR` | 0.0% | Source attribute `HPSA ID` (VARCHAR; publisher has not released a separate field definition). |
| `Designation Type` | `VARCHAR` | 0.0% | Source attribute `Designation Type` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Discipline Class` | `VARCHAR` | 0.0% | Source attribute `HPSA Discipline Class` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Score` | `BIGINT` | 0.0% | Source attribute `HPSA Score` (BIGINT; publisher has not released a separate field definition). |
| `PC MCTA Score` | `DOUBLE` | 29.87% | Source attribute `PC MCTA Score` (DOUBLE; publisher has not released a separate field definition). |
| `Primary State Abbreviation` | `VARCHAR` | 0.0% | Source attribute `Primary State Abbreviation` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Status` | `VARCHAR` | 0.0% | Source attribute `HPSA Status` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Designation Date` | `VARCHAR` | 0.0% | Source attribute `HPSA Designation Date` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Designation Last Update Date` | `VARCHAR` | 0.0% | Source attribute `HPSA Designation Last Update Date` (VARCHAR; publisher has not released a separate field definition). |
| `Metropolitan Indicator` | `VARCHAR` | 0.0% | Source attribute `Metropolitan Indicator` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Geography Identification Number` | `VARCHAR` | 0.0% | Source attribute `HPSA Geography Identification Number` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Degree of Shortage` | `VARCHAR` | 0.0% | Source attribute `HPSA Degree of Shortage` (VARCHAR; publisher has not released a separate field definition). |
| `Withdrawn Date` | `VARCHAR` | 41.61% | Source attribute `Withdrawn Date` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA FTE` | `DOUBLE` | 0.34% | Source attribute `HPSA FTE` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Designation Population` | `DOUBLE` | 0.0% | Source attribute `HPSA Designation Population` (DOUBLE; publisher has not released a separate field definition). |
| `% of Population Below 100% Poverty` | `DOUBLE` | 0.67% | Source attribute `% of Population Below 100% Poverty` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Formal Ratio` | `VARCHAR` | 9.06% | Source attribute `HPSA Formal Ratio` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Population Type` | `VARCHAR` | 0.0% | Source attribute `HPSA Population Type` (VARCHAR; publisher has not released a separate field definition). |
| `Rural Status` | `VARCHAR` | 13.09% | Source attribute `Rural Status` (VARCHAR; publisher has not released a separate field definition). |
| `Break in Designation` | `VARCHAR` | 0.0% | Source attribute `Break in Designation` (VARCHAR; publisher has not released a separate field definition). |
| `Common County Name` | `VARCHAR` | 0.0% | Source attribute `Common County Name` (VARCHAR; publisher has not released a separate field definition). |
| `Common Region Name` | `VARCHAR` | 0.0% | Source attribute `Common Region Name` (VARCHAR; publisher has not released a separate field definition). |
| `Common State Abbreviation` | `VARCHAR` | 0.0% | Source attribute `Common State Abbreviation` (VARCHAR; publisher has not released a separate field definition). |
| `Common State County FIPS Code` | `VARCHAR` | 0.0% | Source attribute `Common State County FIPS Code` (VARCHAR; publisher has not released a separate field definition). |
| `Common State FIPS Code` | `VARCHAR` | 0.0% | Source attribute `Common State FIPS Code` (VARCHAR; publisher has not released a separate field definition). |
| `Common State Name` | `VARCHAR` | 0.0% | Source attribute `Common State Name` (VARCHAR; publisher has not released a separate field definition). |
| `County Equivalent Name` | `VARCHAR` | 0.0% | Source attribute `County Equivalent Name` (VARCHAR; publisher has not released a separate field definition). |
| `County or County Equivalent Federal Information Processing Standard Code` | `VARCHAR` | 0.0% | Source attribute `County or County Equivalent Federal Information Processing Standard Code` (VARCHAR; publisher has not released a separate field definition). |
| `Discipline Class Number` | `BIGINT` | 0.0% | Source attribute `Discipline Class Number` (BIGINT; publisher has not released a separate field definition). |
| `HPSA Component Name` | `VARCHAR` | 0.0% | Source attribute `HPSA Component Name` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Component State Abbreviation` | `VARCHAR` | 0.0% | Source attribute `HPSA Component State Abbreviation` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Component Type Code` | `VARCHAR` | 0.0% | Source attribute `HPSA Component Type Code` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Component Type Description` | `VARCHAR` | 0.0% | Source attribute `HPSA Component Type Description` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Designation Population Type Description` | `VARCHAR` | 0.0% | Source attribute `HPSA Designation Population Type Description` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Estimated Served Population` | `DOUBLE` | 0.34% | Source attribute `HPSA Estimated Served Population` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Estimated Underserved Population` | `DOUBLE` | 0.34% | Source attribute `HPSA Estimated Underserved Population` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Metropolitan Indicator Code` | `VARCHAR` | 0.0% | Source attribute `HPSA Metropolitan Indicator Code` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Population Type Code` | `VARCHAR` | 0.0% | Source attribute `HPSA Population Type Code` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Provider Ratio Goal` | `VARCHAR` | 0.34% | Source attribute `HPSA Provider Ratio Goal` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Resident Civilian Population` | `DOUBLE` | 99.33% | Source attribute `HPSA Resident Civilian Population` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Shortage` | `DOUBLE` | 1.01% | Source attribute `HPSA Shortage` (DOUBLE; publisher has not released a separate field definition). |
| `HPSA Status Code` | `VARCHAR` | 0.0% | Source attribute `HPSA Status Code` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Type Code` | `VARCHAR` | 0.0% | Source attribute `HPSA Type Code` (VARCHAR; publisher has not released a separate field definition). |
| `HPSA Withdrawn Date String` | `VARCHAR` | 41.61% | Source attribute `HPSA Withdrawn Date String` (VARCHAR; publisher has not released a separate field definition). |
| `Primary State FIPS Code` | `VARCHAR` | 0.0% | Source attribute `Primary State FIPS Code` (VARCHAR; publisher has not released a separate field definition). |
| `Primary State Name` | `VARCHAR` | 0.0% | Source attribute `Primary State Name` (VARCHAR; publisher has not released a separate field definition). |
| `Provider Type` | `VARCHAR` | 0.34% | Source attribute `Provider Type` (VARCHAR; publisher has not released a separate field definition). |
| `Rural Status Code` | `VARCHAR` | 13.09% | Source attribute `Rural Status Code` (VARCHAR; publisher has not released a separate field definition). |
| `State Abbreviation` | `VARCHAR` | 0.0% | Source attribute `State Abbreviation` (VARCHAR; publisher has not released a separate field definition). |
| `State and County Federal Information Processing Standard Code` | `VARCHAR` | 0.0% | Source attribute `State and County Federal Information Processing Standard Code` (VARCHAR; publisher has not released a separate field definition). |
| `State FIPS Code` | `VARCHAR` | 0.0% | Source attribute `State FIPS Code` (VARCHAR; publisher has not released a separate field definition). |
| `State Name` | `VARCHAR` | 0.0% | Source attribute `State Name` (VARCHAR; publisher has not released a separate field definition). |
| `U.S. - Mexico Border 100 Kilometer Indicator` | `VARCHAR` | 0.0% | Source attribute `U.S. - Mexico Border 100 Kilometer Indicator` (VARCHAR; publisher has not released a separate field definition). |
| `U.S. - Mexico Border County Indicator` | `VARCHAR` | 0.0% | Source attribute `U.S. - Mexico Border County Indicator` (VARCHAR; publisher has not released a separate field definition). |
| `Data Warehouse Record Create Date` | `VARCHAR` | 0.0% | Source attribute `Data Warehouse Record Create Date` (VARCHAR; publisher has not released a separate field definition). |
| `Data Warehouse Record Create Date Text` | `VARCHAR` | 0.0% | Source attribute `Data Warehouse Record Create Date Text` (VARCHAR; publisher has not released a separate field definition). |
| `hpsa_discipline` | `VARCHAR` | 0.0% | Source attribute `hpsa_discipline` (VARCHAR; publisher has not released a separate field definition). |

## Known Upstream Notes

- Dropped CSV trailing-comma artifacts (`Unnamed: 64`, `Unnamed: 65`) and 8 additional 100%-null columns (10 total columns removed).

## License & Provenance

- **Producer:** Health Resources & Services Administration (HRSA)
- **Upstream source:** [https://data.hrsa.gov/data/download](https://data.hrsa.gov/data/download)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
