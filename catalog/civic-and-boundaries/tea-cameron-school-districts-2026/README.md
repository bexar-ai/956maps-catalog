# TEA Official Independent School District Boundaries (2026, Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/tea-cameron-school-districts-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official Texas Education Agency (TEA) 2026 Independent School District (ISD) boundary polygons intersecting Cameron County, Texas, with TEA district numbers (DISTRICT_C) for joining statewide accountability and enrollment tables.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/tea-cameron-school-districts-2026/tea-cameron-school-districts-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `INTEGER` | 0.0% | Source attribute `FID` (INTEGER; publisher has not released a separate field definition). |
| `GEOID20` | `VARCHAR` | 0.0% | Source attribute `GEOID20` (VARCHAR; publisher has not released a separate field definition). |
| `NAME20` | `VARCHAR` | 0.0% | Source attribute `NAME20` (VARCHAR; publisher has not released a separate field definition). |
| `SDLEA` | `VARCHAR` | 0.0% | Source attribute `SDLEA` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `NAME2` | `VARCHAR` | 0.0% | Source attribute `NAME2` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT_N` | `INTEGER` | 0.0% | Source attribute `DISTRICT_N` (INTEGER; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.0% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT_C` | `VARCHAR` | 0.0% | Source attribute `DISTRICT_C` (VARCHAR; publisher has not released a separate field definition). |
| `NCES_DISTR` | `VARCHAR` | 0.0% | Source attribute `NCES_DISTR` (VARCHAR; publisher has not released a separate field definition). |
| `COLOR` | `INTEGER` | 0.0% | Source attribute `COLOR` (INTEGER; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Education Agency (TEA)
- **Upstream source:** [https://schoolsdata2-tea-texas.opendata.arcgis.com/](https://schoolsdata2-tea-texas.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://tea.texas.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
