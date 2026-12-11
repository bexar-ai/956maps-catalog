# CMS Healthcare Providers: Hospitals, 5-Star Nursing Homes & Dialysis Facilities (Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cms-cameron-healthcare-providers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Centers for Medicare & Medicaid Services (CMS) certified hospitals (6), 5-star rated skilled nursing homes (14), and dialysis centers (11) operating in Cameron County, Texas (including Valley Baptist Brownsville and Harlingen, Valley Regional Medical Center, Harlingen Medical Center, and Rio Grande State Center).

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cms-cameron-healthcare-providers/cms-cameron-healthcare-providers.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `provider_category` | `VARCHAR` | 0.0% | Source attribute `provider_category` (VARCHAR; publisher has not released a separate field definition). |
| `facility_id` | `VARCHAR` | 0.0% | Source attribute `facility_id` (VARCHAR; publisher has not released a separate field definition). |
| `facility_name` | `VARCHAR` | 0.0% | Source attribute `facility_name` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `zip_code` | `VARCHAR` | 0.0% | Source attribute `zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `facility_type` | `VARCHAR` | 0.0% | Source attribute `facility_type` (VARCHAR; publisher has not released a separate field definition). |
| `ownership` | `VARCHAR` | 0.0% | Source attribute `ownership` (VARCHAR; publisher has not released a separate field definition). |
| `overall_star_rating` | `VARCHAR` | 3.23% | Source attribute `overall_star_rating` (VARCHAR; publisher has not released a separate field definition). |
| `emergency_services` | `VARCHAR` | 80.65% | Source attribute `emergency_services` (VARCHAR; publisher has not released a separate field definition). |
| `certified_beds_or_stations` | `DOUBLE` | 19.35% | Source attribute `certified_beds_or_stations` (DOUBLE; publisher has not released a separate field definition). |
## License & Provenance

- **Producer:** Centers for Medicare & Medicaid Services (CMS)
- **Upstream source:** [https://data.cms.gov/provider-data/](https://data.cms.gov/provider-data/)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
