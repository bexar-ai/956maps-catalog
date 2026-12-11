# FCC Broadband Data Collection (BDC) Availability by Census Block Group (Cameron County)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/fcc-bdc-cameron-block-groups/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal Communications Commission (FCC) Broadband Data Collection (BDC) fixed broadband availability summarized across all 327 Census block groups in Cameron County, Texas (GEOID 48061*), directly joinable to Census demographics and EPA EJScreen.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/fcc-bdc-cameron-block-groups/fcc-bdc-cameron-block-groups.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `GEOID` | `VARCHAR` | 0.0% | Geographic Identifier (source field `GEOID`). |
| `CountyName` | `VARCHAR` | 0.0% | County Name (source field `CountyName`). |
| `StateName` | `VARCHAR` | 0.0% | State Name (source field `StateName`). |
| `StateAbbr` | `VARCHAR` | 0.0% | State Abbreviation (source field `StateAbbr`). |
| `TractGEOID` | `VARCHAR` | 0.0% | 11-character Census tract GEOID derived from block-group `GEOID`. |
| `CountyGEOID` | `VARCHAR` | 0.0% | 5-character county FIPS (`48061`) derived from block-group `GEOID`. |
| `StateGEOID` | `VARCHAR` | 0.0% | 2-character state FIPS (`48`) derived from block-group `GEOID`. |
| `TotalPop` | `INTEGER` | 0.0% | Total Population (source field `TotalPop`). |
| `TotalBSLs` | `DOUBLE` | 0.61% | Total Broadband Serviceable Locations (source field `TotalBSLs`). |
| `UnservedBSLs` | `DOUBLE` | 0.61% | Unserved BSLs (source field `UnservedBSLs`). |
| `UnderservedBSLs` | `DOUBLE` | 0.61% | Underserved BSLs (source field `UnderservedBSLs`). |
| `ServedBSLs` | `DOUBLE` | 0.61% | Served BSLs (source field `ServedBSLs`). |
| `UnservedBSLsCopper` | `DOUBLE` | 0.61% | BSLs Unserved by Copper Wire (source field `UnservedBSLsCopper`). |
| `UnderservedBSLsCopper` | `DOUBLE` | 0.61% | BSLs Underserved by Copper Wire (source field `UnderservedBSLsCopper`). |
| `ServedBSLsCopper` | `DOUBLE` | 0.61% | BSLs Served by Copper Wire (source field `ServedBSLsCopper`). |
| `UnservedBSLsCable` | `DOUBLE` | 0.61% | BSLs Unserved by Cable (source field `UnservedBSLsCable`). |
| `UnderservedBSLsCable` | `DOUBLE` | 0.61% | BSLs Underserved by Cable (source field `UnderservedBSLsCable`). |
| `ServedBSLsCable` | `DOUBLE` | 0.61% | BSLs Served by Cable (source field `ServedBSLsCable`). |
| `UnservedBSLsFiber` | `DOUBLE` | 0.61% | BSLs Unserved by Fiber (source field `UnservedBSLsFiber`). |
| `UnderservedBSLsFiber` | `DOUBLE` | 0.61% | BSLs Underserved by Fiber (source field `UnderservedBSLsFiber`). |
| `ServedBSLsFiber` | `DOUBLE` | 0.61% | BSLs Served by Fiber (source field `ServedBSLsFiber`). |
| `UnservedBSLsLTFW` | `DOUBLE` | 0.61% | BSLs Unserved by Licensed Terrestrial Fixed Wireless (source field `UnservedBSLsLTFW`). |
| `UnderservedBSLsLTFW` | `DOUBLE` | 0.61% | BSLs Underserved by Licensed Terrestrial Fixed Wireless (source field `UnderservedBSLsLTFW`). |
| `ServedBSLsLTFW` | `DOUBLE` | 0.61% | BSLs Served by Licensed Terrestrial Fixed Wireless (source field `ServedBSLsLTFW`). |
| `UnservedBSLsLBRTFW` | `DOUBLE` | 0.61% | BSLs Unserved by Licensed-by-Rule Terrestrial Fixed Wireless (source field `UnservedBSLsLBRTFW`). |
| `UnderservedBSLsLBRTFW` | `DOUBLE` | 0.61% | BSLs Underserved by Licensed-by-Rule Terrestrial Fixed Wireless (source field `UnderservedBSLsLBRTFW`). |
| `ServedBSLsLBRTFW` | `DOUBLE` | 0.61% | BSLs Served by Licensed-by-Rule Terrestrial Fixed Wireless (source field `ServedBSLsLBRTFW`). |
| `UnservedBSLs_6monthPrevious` | `DOUBLE` | 0.61% | Unserved BSLs 6 month Previous (source field `UnservedBSLs_6monthPrevious`). |
| `UnderservedBSLs_6monthPrevious` | `DOUBLE` | 0.61% | Underserved BSLs 6 month Previous (source field `UnderservedBSLs_6monthPrevious`). |
| `ServedBSLs_6monthPrevious` | `DOUBLE` | 0.61% | Served BSLs 6 month Previous (source field `ServedBSLs_6monthPrevious`). |
| `ServedBSLsCopper_6monthPrevious` | `DOUBLE` | 0.61% | BSLs Served by Copper Wire 6 month Previous  (source field `ServedBSLsCopper_6monthPrevious`). |
| `ServedBSLsCable_6monthPrevious` | `DOUBLE` | 0.61% | BSLs Served by Cable 6 month Previous (source field `ServedBSLsCable_6monthPrevious`). |
| `ServedBSLsFiber_6monthPrevious` | `DOUBLE` | 0.61% | BSLs Served by Fiber 6 month Previous (source field `ServedBSLsFiber_6monthPrevious`). |
| `ServedBSLsLTFW_6monthPrevious` | `DOUBLE` | 0.61% | BSLs Served by Licensed Terrestrial Fixed Wireless 6 month Previous (source field `ServedBSLsLTFW_6monthPrevious`). |
| `ServedBSLsLBRTFW_6monthPrevious` | `DOUBLE` | 0.61% | BSLs Served by Licensed-by-Rule Terrestrial Fixed Wireless 6 month Previous (source field `ServedBSLsLBRTFW_6monthPrevious`). |
| `UnservedBSLs_12monthPrevious` | `DOUBLE` | 0.61% | Unserved BSLs 12 month Previous (source field `UnservedBSLs_12monthPrevious`). |
| `UnderservedBSLs_12monthPrevious` | `DOUBLE` | 0.61% | Underserved BSLs 12 month Previous (source field `UnderservedBSLs_12monthPrevious`). |
| `ServedBSLs_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs 12 month Previous (source field `ServedBSLs_12monthPrevious`). |
| `ServedBSLsCopper_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs Copper 12 month Previous (source field `ServedBSLsCopper_12monthPrevious`). |
| `ServedBSLsCable_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs Cable 12 month Previous (source field `ServedBSLsCable_12monthPrevious`). |
| `ServedBSLsFiber_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs Fiber 12 month Previous (source field `ServedBSLsFiber_12monthPrevious`). |
| `ServedBSLsLTFW_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs LTFW 12 month Previous (source field `ServedBSLsLTFW_12monthPrevious`). |
| `ServedBSLsLBRTFW_12monthPrevious` | `DOUBLE` | 0.61% | Served BSLs LBRTFW 12 month Previous (source field `ServedBSLsLBRTFW_12monthPrevious`). |
| `Perc_Change_UnservedBSLs_6monthPrevious` | `DOUBLE` | 91.44% | Percent Change UnservedBSLs 6 Month Previous (source field `Perc_Change_UnservedBSLs_6monthPrevious`). |
| `Perc_Change_UnservedBSLs_12monthPrevious` | `DOUBLE` | 90.52% | Percent Change UnservedBSLs 12 Month Previous (source field `Perc_Change_UnservedBSLs_12monthPrevious`). |
| `Perc_Change_UnderservedBSLs_6monthPrevious` | `DOUBLE` | 91.74% | Percent Change UnderservedBSLs 6 Month Previous (source field `Perc_Change_UnderservedBSLs_6monthPrevious`). |
| `Perc_Change_UnderservedBSLs_12monthPrevious` | `DOUBLE` | 90.21% | Percent Change UnderservedBSLs 12 Month Previous (source field `Perc_Change_UnderservedBSLs_12monthPrevious`). |
| `Perc_Change_ServedBSLs_6monthPrevious` | `DOUBLE` | 0.61% | Percent Change ServedBSLs 6 Month Previous (source field `Perc_Change_ServedBSLs_6monthPrevious`). |
| `Perc_Change_ServedBSLs_12monthPrevious` | `DOUBLE` | 0.61% | Percent Change ServedBSLs 12 Month Previous (source field `Perc_Change_ServedBSLs_12monthPrevious`). |
| `UniqueProviders` | `DOUBLE` | 0.61% | Unique Providers (Any Technology) (source field `UniqueProviders`). |
| `UniqueProvidersCopper` | `DOUBLE` | 15.9% | Unique Providers Offering Copper Wire (source field `UniqueProvidersCopper`). |
| `UniqueProvidersCable` | `DOUBLE` | 0.92% | Unique Providers Offering Cable (source field `UniqueProvidersCable`). |
| `UniqueProvidersFiber` | `DOUBLE` | 2.45% | Unique Providers Offering Fiber (source field `UniqueProvidersFiber`). |
| `UniqueProvidersLTFW` | `DOUBLE` | 0.61% | Unique Providers Offering Licensed Terrestrial Fixed Wireless (source field `UniqueProvidersLTFW`). |
| `UniqueProvidersLBRTFW` | `DOUBLE` | 92.97% | Unique Providers Offering Licensed-by-Rule Terrestrial Fixed Wireless (source field `UniqueProvidersLBRTFW`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream `TractGEOID`, `CountyGEOID`, and `StateGEOID` were 100% null in the source layer and have been populated cleanly as string prefixes derived from the 12-character block-group `GEOID`.

## License & Provenance

- **Producer:** Federal Communications Commission (FCC) / Esri PolicyMaps
- **Upstream source:** [https://broadbandmap.fcc.gov/](https://broadbandmap.fcc.gov/)
- **License:** `other` ([Terms of Use](https://www.esri.com/en-us/legal/terms/full-master-agreement))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
