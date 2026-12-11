# US Census LEHD LODES8 Tract-to-Tract Commute Flows (2023, Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/census-lodes8-cameron-od-2023/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Census Bureau LEHD LODES8 (2023) origin-destination commute flows aggregated to Census Tract pairs for all workers living or working in Cameron County, Texas (within-county, inbound from Hidalgo/Willacy/TX, and outbound commutes) broken down by earnings, age, and broad industry sector.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-od-2023/census-lodes8-cameron-od-2023.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `h_tract` | `VARCHAR` | 0.0% | Home (residence) 11-digit Census Tract GEOID (source field `h_tract`). |
| `w_tract` | `VARCHAR` | 0.0% | Work (employment) 11-digit Census Tract GEOID (source field `w_tract`). |
| `S000` | `BIGINT` | 0.0% | Total jobs commuting from home tract to work tract (source field `S000`). |
| `SA01` | `BIGINT` | 0.0% | Source attribute `SA01` (BIGINT; publisher has not released a separate field definition). |
| `SA02` | `BIGINT` | 0.0% | Source attribute `SA02` (BIGINT; publisher has not released a separate field definition). |
| `SA03` | `BIGINT` | 0.0% | Source attribute `SA03` (BIGINT; publisher has not released a separate field definition). |
| `SE01` | `BIGINT` | 0.0% | Source attribute `SE01` (BIGINT; publisher has not released a separate field definition). |
| `SE02` | `BIGINT` | 0.0% | Source attribute `SE02` (BIGINT; publisher has not released a separate field definition). |
| `SE03` | `BIGINT` | 0.0% | Source attribute `SE03` (BIGINT; publisher has not released a separate field definition). |
| `SI01` | `BIGINT` | 0.0% | Source attribute `SI01` (BIGINT; publisher has not released a separate field definition). |
| `SI02` | `BIGINT` | 0.0% | Source attribute `SI02` (BIGINT; publisher has not released a separate field definition). |
| `SI03` | `BIGINT` | 0.0% | Source attribute `SI03` (BIGINT; publisher has not released a separate field definition). |
| `h_county_fips` | `VARCHAR` | 0.0% | Source attribute `h_county_fips` (VARCHAR; publisher has not released a separate field definition). |
| `w_county_fips` | `VARCHAR` | 0.0% | Source attribute `w_county_fips` (VARCHAR; publisher has not released a separate field definition). |
| `commute_flow_type` | `VARCHAR` | 0.0% | Flow direction relative to Cameron County (within_cameron, inbound_to_cameron, outbound_from_cameron) (source field `commute_flow_type`). |

## License & Provenance

- **Producer:** US Census Bureau LEHD
- **Upstream source:** [https://lehd.ces.census.gov/data/](https://lehd.ces.census.gov/data/)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
