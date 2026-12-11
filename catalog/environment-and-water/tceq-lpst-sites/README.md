# TCEQ Leaking Petroleum Storage Tank (LPST) Sites (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-lpst-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TCEQ Leaking Petroleum Storage Tank (LPST) groundwater and soil contamination cases in Cameron County with reported date, closure status, site address, and PST registration numbers.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-lpst-sites/tceq-lpst-sites.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `lpst_id` | `VARCHAR` | 0.0% | Source attribute `lpst_id` (VARCHAR; publisher has not released a separate field definition). |
| `ref_num` | `VARCHAR` | 0.0% | Source attribute `ref_num` (VARCHAR; publisher has not released a separate field definition). |
| `pst_reg` | `VARCHAR` | 3.24% | Source attribute `pst_reg` (VARCHAR; publisher has not released a separate field definition). |
| `site_name` | `VARCHAR` | 0.0% | Source attribute `site_name` (VARCHAR; publisher has not released a separate field definition). |
| `site_address` | `VARCHAR` | 2.74% | Source attribute `site_address` (VARCHAR; publisher has not released a separate field definition). |
| `site_addr_desc` | `VARCHAR` | 7.73% | Source attribute `site_addr_desc` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `zip` | `VARCHAR` | 2.99% | Source attribute `zip` (VARCHAR; publisher has not released a separate field definition). |
| `reported_date` | `VARCHAR` | 5.24% | Source attribute `reported_date` (VARCHAR; publisher has not released a separate field definition). |
| `closure_date` | `VARCHAR` | 4.99% | Source attribute `closure_date` (VARCHAR; publisher has not released a separate field definition). |
| `tceq_region` | `VARCHAR` | 0.0% | Source attribute `tceq_region` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/hedz-nn4q](https://data.texas.gov/resource/hedz-nn4q)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `401`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
