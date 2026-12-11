# TDLR Occupational & Business Licenses Summary by License Type (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-cameron-tdlr-licenses-summary/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Aggregated counts of active Texas Department of Licensing and Regulation (TDLR) occupational and business licenses in Cameron County, Texas, grouped by license type, subtype, and continuing-education flag. Individual tradesperson names, license numbers, and residential addresses are excluded for privacy.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tdlr-licenses-summary/tx-cameron-tdlr-licenses-summary.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `license_type` | `VARCHAR` | 0.0% | Source attribute `license_type` (VARCHAR; publisher has not released a separate field definition). |
| `license_subtype` | `VARCHAR` | 0.0% | Source attribute `license_subtype` (VARCHAR; publisher has not released a separate field definition). |
| `continuing_education_flag` | `VARCHAR` | 0.0% | Source attribute `continuing_education_flag` (VARCHAR; publisher has not released a separate field definition). |
| `active_license_count` | `BIGINT` | 0.0% | Source attribute `active_license_count` (BIGINT; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Department of Licensing and Regulation (TDLR)
- **Upstream source:** [https://data.texas.gov/dataset/TDLR-All-Licenses/7358-krk7](https://data.texas.gov/dataset/TDLR-All-Licenses/7358-krk7)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
