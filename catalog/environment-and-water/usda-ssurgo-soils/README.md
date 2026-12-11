# USDA NRCS SSURGO Soil Survey (Cameron County TX061)

**[Open in data browser](https://956maps.com/#/environment-and-water/usda-ssurgo-soils/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Complete countywide USDA Natural Resources Conservation Service (NRCS) Soil Survey Geographic (SSURGO) dataset for Cameron County (TX061), mapping coastal saline clays (Lomalta, Barrada, Point Isabel), Rio Grande alluvial prime farmland loams (Harlingen, Laredo, Raymondville, Benito), and barrier island dune sands (Mustang, Galveston) enriched with drainage, hydrologic group, prime farmland, foundation limitations (engdwobdcd), and shrink-swell linear extensibility (max_lep_r).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usda-ssurgo-soils/usda-ssurgo-soils.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `mupolygonkey` | `BIGINT` | 0.0% | Unique USDA SSURGO soil polygon primary key. |
| `areasymbol` | `VARCHAR` | 0.0% | USDA Soil Survey Area code (`TX061` = Cameron County, Texas). |
| `musym` | `VARCHAR` | 0.0% | Soil map unit symbol (e.g., `Ha` Harlingen clay, `La` Laredo silty clay loam, `PO` Point Isabel clay loam). |
| `mukey` | `VARCHAR` | 0.0% | USDA SSURGO map unit key joining `mupolygon`, `mapunit`, `muaggatt`, and `component`. |
| `muname` | `VARCHAR` | 0.0% | Official soil map unit name including soil series, surface texture, and slope range. |
| `mukind` | `VARCHAR` | 0.0% | Source attribute `mukind` (VARCHAR; publisher has not released a separate field definition). |
| `farmlndcl` | `VARCHAR` | 0.0% | USDA prime farmland classification. |
| `muacres` | `BIGINT` | 0.0% | Source attribute `muacres` (BIGINT; publisher has not released a separate field definition). |
| `drclassdcd` | `VARCHAR` | 6.61% | Dominant condition natural soil drainage class. |
| `drclasswettest` | `VARCHAR` | 5.9% | Source attribute `drclasswettest` (VARCHAR; publisher has not released a separate field definition). |
| `hydgrpdcd` | `VARCHAR` | 0.71% | Hydrologic soil group (`A` high infiltration through `D` high runoff / slow infiltration). |
| `flodfreqdcd` | `VARCHAR` | 5.9% | Dominant condition flooding frequency class (`None`, `Rare`, `Occasional`, `Frequent`). |
| `flodfreqmax` | `VARCHAR` | 5.9% | Source attribute `flodfreqmax` (VARCHAR; publisher has not released a separate field definition). |
| `pondfreqprs` | `VARCHAR` | 0.0% | Source attribute `pondfreqprs` (VARCHAR; publisher has not released a separate field definition). |
| `wtdepannmin` | `BIGINT` | 64.99% | Minimum annual water table depth in centimeters. |
| `wtdepaprjunmin` | `BIGINT` | 64.99% | Source attribute `wtdepaprjunmin` (BIGINT; publisher has not released a separate field definition). |
| `aws025wta` | `DOUBLE` | 5.9% | Source attribute `aws025wta` (DOUBLE; publisher has not released a separate field definition). |
| `aws050wta` | `DOUBLE` | 5.9% | Source attribute `aws050wta` (DOUBLE; publisher has not released a separate field definition). |
| `aws0100wta` | `DOUBLE` | 5.9% | Source attribute `aws0100wta` (DOUBLE; publisher has not released a separate field definition). |
| `aws0150wta` | `DOUBLE` | 5.9% | Weighted-average available water storage (0–150 cm) in centimeters. |
| `brockdepmin` | `BIGINT` | 100.0% | Minimum depth to bedrock in centimeters. |
| `engdwobdcd` | `VARCHAR` | 0.0% | Engineering rating for dwellings without basements (foundation / shrink-swell / wetness limitation). |
| `engsldcd` | `VARCHAR` | 0.0% | Source attribute `engsldcd` (VARCHAR; publisher has not released a separate field definition). |
| `slopegraddcp` | `DOUBLE` | 5.9% | Source attribute `slopegraddcp` (DOUBLE; publisher has not released a separate field definition). |
| `dom_compname` | `VARCHAR` | 0.0% | Dominant major soil component series name. |
| `dom_comppct` | `BIGINT` | 0.0% | Source attribute `dom_comppct` (BIGINT; publisher has not released a separate field definition). |
| `dom_taxorder` | `VARCHAR` | 5.96% | USDA Soil Taxonomy order of the dominant component (e.g., Vertisols, Mollisols, Inceptisols, Entisols). |
| `dom_taxsubgrp` | `VARCHAR` | 5.96% | Source attribute `dom_taxsubgrp` (VARCHAR; publisher has not released a separate field definition). |
| `max_lep_r` | `DOUBLE` | 5.9% | Maximum representative Linear Extensibility Percent (`lep_r`) across major component horizons — direct quantitative measure of expansive clay shrink-swell potential (>6% = high, >9% = very high). |
| `max_clay_pct` | `DOUBLE` | 5.9% | Maximum representative total clay percentage across major component horizons. |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** USDA Natural Resources Conservation Service (NRCS)
- **Upstream source:** [https://websoilsurvey.nrcs.usda.gov/](https://websoilsurvey.nrcs.usda.gov/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 6,609
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.
