# FCC Broadband Data Collection (BDC) Availability by H3-8 Hexagon (Cameron County)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/fcc-bdc-cameron-h3/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal Communications Commission (FCC) Broadband Data Collection (BDC) fixed broadband availability aggregates by H3 resolution-8 hexagon across Cameron County, Texas, mapping served, underserved, and unserved locations across Brownsville, Harlingen, rural farmland, and colonias.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-h3/fcc-bdc-cameron-h3.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Geographic Identifier (source field `GEOID`). |
| `TotalBSLs` | `INTEGER` | 0.0% | Total Broadband Serviceable Locations (source field `TotalBSLs`). |
| `UnservedBSLs` | `INTEGER` | 0.0% | Unserved BSLs (source field `UnservedBSLs`). |
| `UnderservedBSLs` | `INTEGER` | 0.0% | Underserved BSLs (source field `UnderservedBSLs`). |
| `ServedBSLs` | `INTEGER` | 0.0% | Served BSLs (source field `ServedBSLs`). |
| `UnservedBSLsCopper` | `INTEGER` | 0.0% | BSLs Unserved by Copper Wire (source field `UnservedBSLsCopper`). |
| `UnderservedBSLsCopper` | `INTEGER` | 0.0% | BSLs Underserved by Copper Wire (source field `UnderservedBSLsCopper`). |
| `ServedBSLsCopper` | `INTEGER` | 0.0% | BSLs Served by Copper Wire (source field `ServedBSLsCopper`). |
| `UnservedBSLsCable` | `INTEGER` | 0.0% | BSLs Unserved by Cable (source field `UnservedBSLsCable`). |
| `UnderservedBSLsCable` | `INTEGER` | 0.0% | BSLs Underserved by Cable (source field `UnderservedBSLsCable`). |
| `ServedBSLsCable` | `INTEGER` | 0.0% | BSLs Served by Cable (source field `ServedBSLsCable`). |
| `UnservedBSLsFiber` | `INTEGER` | 0.0% | BSLs Unserved by Fiber (source field `UnservedBSLsFiber`). |
| `UnderservedBSLsFiber` | `INTEGER` | 0.0% | BSLs Underserved by Fiber (source field `UnderservedBSLsFiber`). |
| `ServedBSLsFiber` | `INTEGER` | 0.0% | BSLs Served by Fiber (source field `ServedBSLsFiber`). |
| `UnservedBSLsLTFW` | `INTEGER` | 0.0% | BSLs Unserved by Licensed Terrestrial Fixed Wireless (source field `UnservedBSLsLTFW`). |
| `UnderservedBSLsLTFW` | `INTEGER` | 0.0% | BSLs Underserved by Licensed Terrestrial Fixed Wireless (source field `UnderservedBSLsLTFW`). |
| `ServedBSLsLTFW` | `INTEGER` | 0.0% | BSLs Served by Licensed Terrestrial Fixed Wireless (source field `ServedBSLsLTFW`). |
| `UnservedBSLsLBRTFW` | `INTEGER` | 0.0% | BSLs Unserved by Licensed-by-Rule Terrestrial Fixed Wireless (source field `UnservedBSLsLBRTFW`). |
| `UnderservedBSLsLBRTFW` | `INTEGER` | 0.0% | BSLs Underserved by Licensed-by-Rule Terrestrial Fixed Wireless (source field `UnderservedBSLsLBRTFW`). |
| `ServedBSLsLBRTFW` | `INTEGER` | 0.0% | BSLs Served by Licensed-by-Rule Terrestrial Fixed Wireless (source field `ServedBSLsLBRTFW`). |
| `UnservedBSLs_6monthPrevious` | `DOUBLE` | 0.31% | Unserved BSLs 6 month Previous (source field `UnservedBSLs_6monthPrevious`). |
| `UnderservedBSLs_6monthPrevious` | `DOUBLE` | 0.31% | Underserved BSLs 6 month Previous (source field `UnderservedBSLs_6monthPrevious`). |
| `ServedBSLs_6monthPrevious` | `DOUBLE` | 0.31% | Served BSLs 6 month Previous (source field `ServedBSLs_6monthPrevious`). |
| `ServedBSLsCopper_6monthPrevious` | `DOUBLE` | 0.31% | BSLs Served by Copper Wire 6 month Previous  (source field `ServedBSLsCopper_6monthPrevious`). |
| `ServedBSLsCable_6monthPrevious` | `DOUBLE` | 0.31% | BSLs Served by Cable 6 month Previous (source field `ServedBSLsCable_6monthPrevious`). |
| `ServedBSLsFiber_6monthPrevious` | `DOUBLE` | 0.31% | BSLs Served by Fiber 6 month Previous (source field `ServedBSLsFiber_6monthPrevious`). |
| `ServedBSLsLTFW_6monthPrevious` | `DOUBLE` | 0.31% | BSLs Served by Licensed Terrestrial Fixed Wireless 6 month Previous (source field `ServedBSLsLTFW_6monthPrevious`). |
| `ServedBSLsLBRTFW_6monthPrevious` | `DOUBLE` | 0.31% | BSLs Served by Licensed-by-Rule Terrestrial Fixed Wireless 6 month Previous (source field `ServedBSLsLBRTFW_6monthPrevious`). |
| `UnservedBSLs_12monthPrevious` | `DOUBLE` | 0.8% | Unserved BSLs 12 month Previous (source field `UnservedBSLs_12monthPrevious`). |
| `UnderservedBSLs_12monthPrevious` | `DOUBLE` | 0.8% | Underserved BSLs 12 month Previous (source field `UnderservedBSLs_12monthPrevious`). |
| `ServedBSLs_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs 12 month Previous (source field `ServedBSLs_12monthPrevious`). |
| `ServedBSLsCopper_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs Copper 12 month Previous (source field `ServedBSLsCopper_12monthPrevious`). |
| `ServedBSLsCable_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs Cable 12 month Previous (source field `ServedBSLsCable_12monthPrevious`). |
| `ServedBSLsFiber_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs Fiber 12 month Previous (source field `ServedBSLsFiber_12monthPrevious`). |
| `ServedBSLsLTFW_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs LTFW 12 month Previous (source field `ServedBSLsLTFW_12monthPrevious`). |
| `ServedBSLsLBRTFW_12monthPrevious` | `DOUBLE` | 0.8% | Served BSLs LBRTFW 12 month Previous (source field `ServedBSLsLBRTFW_12monthPrevious`). |
| `Perc_Change_UnservedBSLs_6monthPrevious` | `DOUBLE` | 94.88% | Percent Change UnservedBSLs 6 Month Previous (source field `Perc_Change_UnservedBSLs_6monthPrevious`). |
| `Perc_Change_UnservedBSLs_12monthPrevious` | `DOUBLE` | 94.7% | Percent Change UnservedBSLs 12 Month Previous (source field `Perc_Change_UnservedBSLs_12monthPrevious`). |
| `Perc_Change_UnderservedBSLs_6monthPrevious` | `DOUBLE` | 97.16% | Percent Change UnderservedBSLs 6 Month Previous (source field `Perc_Change_UnderservedBSLs_6monthPrevious`). |
| `Perc_Change_UnderservedBSLs_12monthPrevious` | `DOUBLE` | 96.61% | Percent Change UnderservedBSLs 12 Month Previous (source field `Perc_Change_UnderservedBSLs_12monthPrevious`). |
| `Perc_Change_ServedBSLs_6monthPrevious` | `DOUBLE` | 1.6% | Percent Change ServedBSLs 6 Month Previous (source field `Perc_Change_ServedBSLs_6monthPrevious`). |
| `Perc_Change_ServedBSLs_12monthPrevious` | `DOUBLE` | 2.16% | Percent Change ServedBSLs 12 Month Previous (source field `Perc_Change_ServedBSLs_12monthPrevious`). |
| `UniqueProviders` | `INTEGER` | 0.0% | Unique Providers (Any Technology) (source field `UniqueProviders`). |
| `UniqueProvidersCopper` | `DOUBLE` | 69.42% | Unique Providers Offering Copper Wire (source field `UniqueProvidersCopper`). |
| `UniqueProvidersCable` | `DOUBLE` | 36.5% | Unique Providers Offering Cable (source field `UniqueProvidersCable`). |
| `UniqueProvidersFiber` | `DOUBLE` | 47.84% | Unique Providers Offering Fiber (source field `UniqueProvidersFiber`). |
| `UniqueProvidersLTFW` | `DOUBLE` | 1.05% | Unique Providers Offering Licensed Terrestrial Fixed Wireless (source field `UniqueProvidersLTFW`). |
| `UniqueProvidersLBRTFW` | `DOUBLE` | 89.03% | Unique Providers Offering Licensed-by-Rule Terrestrial Fixed Wireless (source field `UniqueProvidersLBRTFW`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Communications Commission (FCC) / Esri PolicyMaps
- **Upstream source:** [https://broadbandmap.fcc.gov/](https://broadbandmap.fcc.gov/)
- **License:** `other` ([Terms of Use](https://www.esri.com/en-us/legal/terms/full-master-agreement))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
