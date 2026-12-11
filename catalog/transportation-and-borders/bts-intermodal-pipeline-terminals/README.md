# BTS NTAD Intermodal Pipeline Terminals (Cameron County Energy Logistics)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-intermodal-pipeline-terminals/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USDOT BTS petroleum and refined-product pipeline distribution terminals serving Cameron County and cross-border Mexico fuel trade.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-pipeline-terminals/bts-intermodal-pipeline-terminals.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `TERM_ID` | `VARCHAR` | 0.0% | Source attribute `TERM_ID` (VARCHAR; publisher has not released a separate field definition). |
| `IRS_ID` | `VARCHAR` | 0.0% | Source attribute `IRS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `HIFLD_ID` | `VARCHAR` | 0.0% | Source attribute `HIFLD_ID` (VARCHAR; publisher has not released a separate field definition). |
| `COMP_NAME` | `VARCHAR` | 0.0% | Source attribute `COMP_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `TERM_NAME` | `VARCHAR` | 0.0% | Source attribute `TERM_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS` | `VARCHAR` | 0.0% | Source attribute `ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_FIPS` | `VARCHAR` | 0.0% | Source attribute `STATE_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_FIPS` | `VARCHAR` | 0.0% | Source attribute `CNTY_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `TRUCK` | `VARCHAR` | 0.0% | Source attribute `TRUCK` (VARCHAR; publisher has not released a separate field definition). |
| `RAIL` | `VARCHAR` | 0.0% | Source attribute `RAIL` (VARCHAR; publisher has not released a separate field definition). |
| `WATER` | `VARCHAR` | 0.0% | Source attribute `WATER` (VARCHAR; publisher has not released a separate field definition). |
| `CAPACITY` | `BIGINT` | 0.0% | Terminal shell storage capacity in **barrels** (BTS/EIA). |
| `CRUDE_OIL` | `VARCHAR` | 0.0% | Source attribute `CRUDE_OIL` (VARCHAR; publisher has not released a separate field definition). |
| `REFINED` | `VARCHAR` | 0.0% | Source attribute `REFINED` (VARCHAR; publisher has not released a separate field definition). |
| `PET_CHEM` | `VARCHAR` | 0.0% | Source attribute `PET_CHEM` (VARCHAR; publisher has not released a separate field definition). |
| `NGL` | `VARCHAR` | 0.0% | Source attribute `NGL` (VARCHAR; publisher has not released a separate field definition). |
| `GASOLINE` | `VARCHAR` | 0.0% | Source attribute `GASOLINE` (VARCHAR; publisher has not released a separate field definition). |
| `DISTILLATE` | `VARCHAR` | 0.0% | Source attribute `DISTILLATE` (VARCHAR; publisher has not released a separate field definition). |
| `BIODIESEL` | `VARCHAR` | 0.0% | Source attribute `BIODIESEL` (VARCHAR; publisher has not released a separate field definition). |
| `JETFUEL` | `VARCHAR` | 0.0% | Source attribute `JETFUEL` (VARCHAR; publisher has not released a separate field definition). |
| `ETHANOL` | `VARCHAR` | 0.0% | Source attribute `ETHANOL` (VARCHAR; publisher has not released a separate field definition). |
| `WEBSITE` | `VARCHAR` | 0.0% | Source attribute `WEBSITE` (VARCHAR; publisher has not released a separate field definition). |
| `GOOGLE` | `VARCHAR` | 0.0% | Source attribute `GOOGLE` (VARCHAR; publisher has not released a separate field definition). |
| `BING` | `VARCHAR` | 0.0% | Source attribute `BING` (VARCHAR; publisher has not released a separate field definition). |
| `ZOOMEARTH` | `VARCHAR` | 0.0% | Source attribute `ZOOMEARTH` (VARCHAR; publisher has not released a separate field definition). |
| `VAL_DATE` | `VARCHAR` | 0.0% | Source attribute `VAL_DATE` (VARCHAR; publisher has not released a separate field definition). |
| `SOURCE` | `VARCHAR` | 0.0% | Source attribute `SOURCE` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- `CAPACITY` was cast from text to integer and represents shell storage capacity in **barrels** per BTS/EIA conventions. Upstream `VAL_DATE` vintage is `2021-02-20`.

## License & Provenance

- **Producer:** USDOT Bureau of Transportation Statistics (NTAD)
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Pipeline_Terminals/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Pipeline_Terminals/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
