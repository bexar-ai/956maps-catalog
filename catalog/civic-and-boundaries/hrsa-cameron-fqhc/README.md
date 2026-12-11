# HRSA Federally Qualified Health Centers & Safety-Net Clinics (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/hrsa-cameron-fqhc/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active Health Resources & Services Administration (HRSA) Federally Qualified Health Center (FQHC) service delivery and look-alike clinic locations in Cameron County, Texas (8 sites including Brownsville Community Health Clinic, Su Clinica Harlingen/Brownsville/Santa Rosa, and New Horizon Medical/Health Center sites).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/hrsa-cameron-fqhc/hrsa-cameron-fqhc.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `Health Center Type` | `VARCHAR` | 0.0% | Source attribute `Health Center Type` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Number` | `VARCHAR` | 0.0% | Source attribute `Health Center Number` (VARCHAR; publisher has not released a separate field definition). |
| `BHCMIS Organization Identification Number` | `VARCHAR` | 0.0% | Source attribute `BHCMIS Organization Identification Number` (VARCHAR; publisher has not released a separate field definition). |
| `BPHC Assigned Number` | `VARCHAR` | 0.0% | Source attribute `BPHC Assigned Number` (VARCHAR; publisher has not released a separate field definition). |
| `Site Name` | `VARCHAR` | 0.0% | Source attribute `Site Name` (VARCHAR; publisher has not released a separate field definition). |
| `Site Address` | `VARCHAR` | 0.0% | Source attribute `Site Address` (VARCHAR; publisher has not released a separate field definition). |
| `Site City` | `VARCHAR` | 0.0% | Source attribute `Site City` (VARCHAR; publisher has not released a separate field definition). |
| `Site State Abbreviation` | `VARCHAR` | 0.0% | Source attribute `Site State Abbreviation` (VARCHAR; publisher has not released a separate field definition). |
| `Site Postal Code` | `VARCHAR` | 0.0% | Source attribute `Site Postal Code` (VARCHAR; publisher has not released a separate field definition). |
| `Site Web Address` | `VARCHAR` | 37.5% | Source attribute `Site Web Address` (VARCHAR; publisher has not released a separate field definition). |
| `Operating Hours per Week` | `DOUBLE` | 0.0% | Source attribute `Operating Hours per Week` (DOUBLE; publisher has not released a separate field definition). |
| `Health Center Location Setting Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Location Setting Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Service Delivery Site Location Setting Description` | `VARCHAR` | 0.0% | Source attribute `Health Center Service Delivery Site Location Setting Description` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Status Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Status Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Site Status Description` | `VARCHAR` | 0.0% | Source attribute `Site Status Description` (VARCHAR; publisher has not released a separate field definition). |
| `FQHC Site Medicare Billing Number` | `VARCHAR` | 25.0% | Source attribute `FQHC Site Medicare Billing Number` (VARCHAR; publisher has not released a separate field definition). |
| `FQHC Site NPI Number` | `DOUBLE` | 50.0% | Source attribute `FQHC Site NPI Number` (DOUBLE; publisher has not released a separate field definition). |
| `Health Center Location Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Location Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Location Type Description` | `VARCHAR` | 0.0% | Source attribute `Health Center Location Type Description` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Type Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Type Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Type Description` | `VARCHAR` | 0.0% | Source attribute `Health Center Type Description` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Operator Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Operator Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Operator Description` | `VARCHAR` | 0.0% | Source attribute `Health Center Operator Description` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Operating Schedule Identification Number` | `BIGINT` | 0.0% | Source attribute `Health Center Operating Schedule Identification Number` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Operational Schedule Description` | `VARCHAR` | 0.0% | Source attribute `Health Center Operational Schedule Description` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Operating Calendar Surrogate Key` | `BIGINT` | 0.0% | Source attribute `Health Center Operating Calendar Surrogate Key` (BIGINT; publisher has not released a separate field definition). |
| `Health Center Operating Calendar` | `VARCHAR` | 0.0% | Source attribute `Health Center Operating Calendar` (VARCHAR; publisher has not released a separate field definition). |
| `Site Added to Scope this Date` | `VARCHAR` | 0.0% | Source attribute `Site Added to Scope this Date` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Name` | `VARCHAR` | 0.0% | Source attribute `Health Center Name` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Organization Street Address` | `VARCHAR` | 0.0% | Source attribute `Health Center Organization Street Address` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Organization City` | `VARCHAR` | 0.0% | Source attribute `Health Center Organization City` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Organization State` | `VARCHAR` | 0.0% | Source attribute `Health Center Organization State` (VARCHAR; publisher has not released a separate field definition). |
| `Health Center Organization ZIP Code` | `VARCHAR` | 0.0% | Source attribute `Health Center Organization ZIP Code` (VARCHAR; publisher has not released a separate field definition). |
| `Grantee Organization Type Description` | `VARCHAR` | 0.0% | Source attribute `Grantee Organization Type Description` (VARCHAR; publisher has not released a separate field definition). |
| `Geocoding Artifact Address Primary X Coordinate` | `DOUBLE` | 0.0% | Source attribute `Geocoding Artifact Address Primary X Coordinate` (DOUBLE; publisher has not released a separate field definition). |
| `Geocoding Artifact Address Primary Y Coordinate` | `DOUBLE` | 0.0% | Source attribute `Geocoding Artifact Address Primary Y Coordinate` (DOUBLE; publisher has not released a separate field definition). |
| `U.S. - Mexico Border 100 Kilometer Indicator` | `VARCHAR` | 0.0% | Source attribute `U.S. - Mexico Border 100 Kilometer Indicator` (VARCHAR; publisher has not released a separate field definition). |
| `U.S. - Mexico Border County Indicator` | `VARCHAR` | 0.0% | Source attribute `U.S. - Mexico Border County Indicator` (VARCHAR; publisher has not released a separate field definition). |
| `State and County Federal Information Processing Standard Code` | `VARCHAR` | 0.0% | Source attribute `State and County Federal Information Processing Standard Code` (VARCHAR; publisher has not released a separate field definition). |
| `Complete County Name` | `VARCHAR` | 0.0% | Source attribute `Complete County Name` (VARCHAR; publisher has not released a separate field definition). |
| `County Equivalent Name` | `VARCHAR` | 0.0% | Source attribute `County Equivalent Name` (VARCHAR; publisher has not released a separate field definition). |
| `County Description` | `VARCHAR` | 0.0% | Source attribute `County Description` (VARCHAR; publisher has not released a separate field definition). |
| `HHS Region Code` | `VARCHAR` | 0.0% | Source attribute `HHS Region Code` (VARCHAR; publisher has not released a separate field definition). |
| `HHS Region Name` | `VARCHAR` | 0.0% | Source attribute `HHS Region Name` (VARCHAR; publisher has not released a separate field definition). |
| `State FIPS Code` | `VARCHAR` | 0.0% | Source attribute `State FIPS Code` (VARCHAR; publisher has not released a separate field definition). |
| `State Name` | `VARCHAR` | 0.0% | Source attribute `State Name` (VARCHAR; publisher has not released a separate field definition). |
| `State FIPS and Congressional District Number Code` | `VARCHAR` | 0.0% | Source attribute `State FIPS and Congressional District Number Code` (VARCHAR; publisher has not released a separate field definition). |
| `Congressional District Number` | `BIGINT` | 0.0% | Source attribute `Congressional District Number` (BIGINT; publisher has not released a separate field definition). |
| `Congressional District Name` | `VARCHAR` | 0.0% | Source attribute `Congressional District Name` (VARCHAR; publisher has not released a separate field definition). |
| `Congressional District Code` | `VARCHAR` | 0.0% | Source attribute `Congressional District Code` (VARCHAR; publisher has not released a separate field definition). |
| `U.S. Congressional Representative Name` | `VARCHAR` | 0.0% | Source attribute `U.S. Congressional Representative Name` (VARCHAR; publisher has not released a separate field definition). |
| `Name of U.S. Senator Number One` | `VARCHAR` | 0.0% | Source attribute `Name of U.S. Senator Number One` (VARCHAR; publisher has not released a separate field definition). |
| `Name of U.S. Senator Number Two` | `VARCHAR` | 0.0% | Source attribute `Name of U.S. Senator Number Two` (VARCHAR; publisher has not released a separate field definition). |
| `Data Warehouse Record Create Date` | `VARCHAR` | 0.0% | Source attribute `Data Warehouse Record Create Date` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Dropped CSV trailing-comma artifact (`Unnamed: 55`) and 0 additional 100%-null columns.

## License & Provenance

- **Producer:** Health Resources & Services Administration (HRSA)
- **Upstream source:** [https://data.hrsa.gov/data/download](https://data.hrsa.gov/data/download)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
