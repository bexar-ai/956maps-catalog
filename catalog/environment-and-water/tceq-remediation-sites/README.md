# TCEQ Remediation Division Records — VCP, IHWCA, IOP & MSD (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/tceq-remediation-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TCEQ Remediation Division filings and site records in Cameron County across Voluntary Cleanup Program (VCP), Industrial & Hazardous Waste Corrective Action (IHWCA), Innocent Owner/Operator Program (IOP), and Municipal Setting Designations (MSD).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-remediation-sites/tceq-remediation-sites.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `pgm_area_cd` | `VARCHAR` | 0.0% | Source attribute `pgm_area_cd` (VARCHAR; publisher has not released a separate field definition). |
| `lgl_ident_txt` | `VARCHAR` | 0.0% | Source attribute `lgl_ident_txt` (VARCHAR; publisher has not released a separate field definition). |
| `comm_recd_sent_dt` | `VARCHAR` | 0.0% | Source attribute `comm_recd_sent_dt` (VARCHAR; publisher has not released a separate field definition). |
| `dir_cd` | `VARCHAR` | 0.0% | Source attribute `dir_cd` (VARCHAR; publisher has not released a separate field definition). |
| `comm_typ_cd` | `VARCHAR` | 0.0% | Source attribute `comm_typ_cd` (VARCHAR; publisher has not released a separate field definition). |
| `comm_doc_dt` | `VARCHAR` | 0.0% | Source attribute `comm_doc_dt` (VARCHAR; publisher has not released a separate field definition). |
| `comm_id` | `VARCHAR` | 0.0% | Source attribute `comm_id` (VARCHAR; publisher has not released a separate field definition). |
| `alt_reg_ent_name` | `VARCHAR` | 0.0% | Source attribute `alt_reg_ent_name` (VARCHAR; publisher has not released a separate field definition). |
| `deliv_txt` | `VARCHAR` | 24.04% | Source attribute `deliv_txt` (VARCHAR; publisher has not released a separate field definition). |
| `city_name` | `VARCHAR` | 24.04% | Source attribute `city_name` (VARCHAR; publisher has not released a separate field definition). |
| `cnty_name` | `VARCHAR` | 0.0% | Source attribute `cnty_name` (VARCHAR; publisher has not released a separate field definition). |
| `phys_loc_desc_txt` | `VARCHAR` | 52.83% | Source attribute `phys_loc_desc_txt` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Commission on Environmental Quality (TCEQ) via data.texas.gov
- **Upstream source:** [https://data.texas.gov/resource/bssc-pq4k](https://data.texas.gov/resource/bssc-pq4k)
- **License:** `other` ([Terms of Use](https://data.texas.gov/))
- **CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Rows:** `653`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
