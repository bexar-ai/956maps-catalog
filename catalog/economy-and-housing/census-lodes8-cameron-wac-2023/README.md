# US Census LEHD LODES8 Workplace Employment by Census Block (2023, Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/census-lodes8-cameron-wac-2023/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Census Bureau LEHD LODES8 (2023) Workplace Area Characteristics (all jobs S000/JT00) for Cameron County, Texas (FIPS 48061), joined directly onto 2020 Census Block polygons. Maps job concentration by earnings tier, age group, and 20 NAICS sectors (CNS01–CNS20) across Port of Brownsville, Starbase/Boca Chica, Downtown Brownsville, Harlingen Medical District, and South Padre Island.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-wac-2023/census-lodes8-cameron-wac-2023.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `w_geocode` | `VARCHAR` | 0.0% | 2020 Census Block 15-digit FIPS GEOID (workplace) (source field `w_geocode`). |
| `TRACT` | `VARCHAR` | 0.0% | Source attribute `TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `BLOCK` | `VARCHAR` | 0.0% | Source attribute `BLOCK` (VARCHAR; publisher has not released a separate field definition). |
| `AREALAND` | `INTEGER` | 0.0% | Source attribute `AREALAND` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `C000` | `BIGINT` | 0.0% | Total number of jobs in block (source field `C000`). |
| `CA01` | `BIGINT` | 0.0% | Jobs for workers age 29 or younger (source field `CA01`). |
| `CA02` | `BIGINT` | 0.0% | Jobs for workers age 30 to 54 (source field `CA02`). |
| `CA03` | `BIGINT` | 0.0% | Jobs for workers age 55 or older (source field `CA03`). |
| `CE01` | `BIGINT` | 0.0% | Jobs with earnings $1,250/month or less (source field `CE01`). |
| `CE02` | `BIGINT` | 0.0% | Jobs with earnings $1,251/month to $3,333/month (source field `CE02`). |
| `CE03` | `BIGINT` | 0.0% | Jobs with earnings greater than $3,333/month (source field `CE03`). |
| `CNS01` | `BIGINT` | 0.0% | Source attribute `CNS01` (BIGINT; publisher has not released a separate field definition). |
| `CNS02` | `BIGINT` | 0.0% | Source attribute `CNS02` (BIGINT; publisher has not released a separate field definition). |
| `CNS03` | `BIGINT` | 0.0% | Source attribute `CNS03` (BIGINT; publisher has not released a separate field definition). |
| `CNS04` | `BIGINT` | 0.0% | Source attribute `CNS04` (BIGINT; publisher has not released a separate field definition). |
| `CNS05` | `BIGINT` | 0.0% | Source attribute `CNS05` (BIGINT; publisher has not released a separate field definition). |
| `CNS06` | `BIGINT` | 0.0% | Source attribute `CNS06` (BIGINT; publisher has not released a separate field definition). |
| `CNS07` | `BIGINT` | 0.0% | Source attribute `CNS07` (BIGINT; publisher has not released a separate field definition). |
| `CNS08` | `BIGINT` | 0.0% | Source attribute `CNS08` (BIGINT; publisher has not released a separate field definition). |
| `CNS09` | `BIGINT` | 0.0% | Source attribute `CNS09` (BIGINT; publisher has not released a separate field definition). |
| `CNS10` | `BIGINT` | 0.0% | Source attribute `CNS10` (BIGINT; publisher has not released a separate field definition). |
| `CNS11` | `BIGINT` | 0.0% | Source attribute `CNS11` (BIGINT; publisher has not released a separate field definition). |
| `CNS12` | `BIGINT` | 0.0% | Source attribute `CNS12` (BIGINT; publisher has not released a separate field definition). |
| `CNS13` | `BIGINT` | 0.0% | Source attribute `CNS13` (BIGINT; publisher has not released a separate field definition). |
| `CNS14` | `BIGINT` | 0.0% | Source attribute `CNS14` (BIGINT; publisher has not released a separate field definition). |
| `CNS15` | `BIGINT` | 0.0% | Source attribute `CNS15` (BIGINT; publisher has not released a separate field definition). |
| `CNS16` | `BIGINT` | 0.0% | Source attribute `CNS16` (BIGINT; publisher has not released a separate field definition). |
| `CNS17` | `BIGINT` | 0.0% | Source attribute `CNS17` (BIGINT; publisher has not released a separate field definition). |
| `CNS18` | `BIGINT` | 0.0% | Source attribute `CNS18` (BIGINT; publisher has not released a separate field definition). |
| `CNS19` | `BIGINT` | 0.0% | Source attribute `CNS19` (BIGINT; publisher has not released a separate field definition). |
| `CNS20` | `BIGINT` | 0.0% | Source attribute `CNS20` (BIGINT; publisher has not released a separate field definition). |
| `CR01` | `BIGINT` | 0.0% | Source attribute `CR01` (BIGINT; publisher has not released a separate field definition). |
| `CR02` | `BIGINT` | 0.0% | Source attribute `CR02` (BIGINT; publisher has not released a separate field definition). |
| `CR03` | `BIGINT` | 0.0% | Source attribute `CR03` (BIGINT; publisher has not released a separate field definition). |
| `CR04` | `BIGINT` | 0.0% | Source attribute `CR04` (BIGINT; publisher has not released a separate field definition). |
| `CR05` | `BIGINT` | 0.0% | Source attribute `CR05` (BIGINT; publisher has not released a separate field definition). |
| `CR07` | `BIGINT` | 0.0% | Source attribute `CR07` (BIGINT; publisher has not released a separate field definition). |
| `CT01` | `BIGINT` | 0.0% | Source attribute `CT01` (BIGINT; publisher has not released a separate field definition). |
| `CT02` | `BIGINT` | 0.0% | Source attribute `CT02` (BIGINT; publisher has not released a separate field definition). |
| `CD01` | `BIGINT` | 0.0% | Source attribute `CD01` (BIGINT; publisher has not released a separate field definition). |
| `CD02` | `BIGINT` | 0.0% | Source attribute `CD02` (BIGINT; publisher has not released a separate field definition). |
| `CD03` | `BIGINT` | 0.0% | Source attribute `CD03` (BIGINT; publisher has not released a separate field definition). |
| `CD04` | `BIGINT` | 0.0% | Source attribute `CD04` (BIGINT; publisher has not released a separate field definition). |
| `CS01` | `BIGINT` | 0.0% | Source attribute `CS01` (BIGINT; publisher has not released a separate field definition). |
| `CS02` | `BIGINT` | 0.0% | Source attribute `CS02` (BIGINT; publisher has not released a separate field definition). |
| `CFA01` | `BIGINT` | 0.0% | Source attribute `CFA01` (BIGINT; publisher has not released a separate field definition). |
| `CFA02` | `BIGINT` | 0.0% | Source attribute `CFA02` (BIGINT; publisher has not released a separate field definition). |
| `CFA03` | `BIGINT` | 0.0% | Source attribute `CFA03` (BIGINT; publisher has not released a separate field definition). |
| `CFA04` | `BIGINT` | 0.0% | Source attribute `CFA04` (BIGINT; publisher has not released a separate field definition). |
| `CFA05` | `BIGINT` | 0.0% | Source attribute `CFA05` (BIGINT; publisher has not released a separate field definition). |
| `CFS01` | `BIGINT` | 0.0% | Source attribute `CFS01` (BIGINT; publisher has not released a separate field definition). |
| `CFS02` | `BIGINT` | 0.0% | Source attribute `CFS02` (BIGINT; publisher has not released a separate field definition). |
| `CFS03` | `BIGINT` | 0.0% | Source attribute `CFS03` (BIGINT; publisher has not released a separate field definition). |
| `CFS04` | `BIGINT` | 0.0% | Source attribute `CFS04` (BIGINT; publisher has not released a separate field definition). |
| `CFS05` | `BIGINT` | 0.0% | Source attribute `CFS05` (BIGINT; publisher has not released a separate field definition). |
| `createdate` | `BIGINT` | 0.0% | Source attribute `createdate` (BIGINT; publisher has not released a separate field definition). |
| `tract_geoid` | `VARCHAR` | 0.0% | Source attribute `tract_geoid` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Census Bureau LEHD
- **Upstream source:** [https://lehd.ces.census.gov/data/](https://lehd.ces.census.gov/data/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
