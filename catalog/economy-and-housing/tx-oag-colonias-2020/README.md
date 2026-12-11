# Texas OAG / TWDB Colonias Boundaries & Infrastructure Classification (2020, Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-oag-colonias-2020/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

172 Texas Office of the Attorney General (OAG) / TWDB colonias boundary polygons in Cameron County (2020 inventory) with statutory infrastructure classification (`COLOR_CLAS`: Red=40, Yellow=41, Green=91), water/wastewater service indicators, and subdivision plat dates.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-oag-colonias-2020/tx-oag-colonias-2020.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `INTEGER` | 0.0% | Source attribute `FID` (INTEGER; publisher has not released a separate field definition). |
| `AREA` | `DOUBLE` | 0.0% | Source attribute `AREA` (DOUBLE; publisher has not released a separate field definition). |
| `PERIMETER` | `DOUBLE` | 0.0% | Source attribute `PERIMETER` (DOUBLE; publisher has not released a separate field definition). |
| `COL_ALL2_` | `INTEGER` | 0.0% | Source attribute `COL_ALL2_` (INTEGER; publisher has not released a separate field definition). |
| `COL_ALL2_I` | `INTEGER` | 0.0% | Source attribute `COL_ALL2_I` (INTEGER; publisher has not released a separate field definition). |
| `MNUMBER` | `VARCHAR` | 0.0% | Source attribute `MNUMBER` (VARCHAR; publisher has not released a separate field definition). |
| `MNUMBER_1` | `VARCHAR` | 0.0% | Source attribute `MNUMBER_1` (VARCHAR; publisher has not released a separate field definition). |
| `SUBD_ID` | `VARCHAR` | 0.0% | Source attribute `SUBD_ID` (VARCHAR; publisher has not released a separate field definition). |
| `COMM_NM` | `VARCHAR` | 0.0% | Source attribute `COMM_NM` (VARCHAR; publisher has not released a separate field definition). |
| `ALTERNATEN` | `VARCHAR` | 61.05% | Source attribute `ALTERNATEN` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTYNAME` | `VARCHAR` | 0.0% | Source attribute `COUNTYNAME` (VARCHAR; publisher has not released a separate field definition). |
| `ESTIMATEDP` | `INTEGER` | 0.0% | Source attribute `ESTIMATEDP` (INTEGER; publisher has not released a separate field definition). |
| `NEARESTCIT` | `VARCHAR` | 80.23% | Source attribute `NEARESTCIT` (VARCHAR; publisher has not released a separate field definition). |
| `INCORPORAT` | `VARCHAR` | 0.0% | Source attribute `INCORPORAT` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION` | `VARCHAR` | 34.3% | Source attribute `LOCATION` (VARCHAR; publisher has not released a separate field definition). |
| `AREA_ACRES` | `INTEGER` | 0.0% | Source attribute `AREA_ACRES` (INTEGER; publisher has not released a separate field definition). |
| `PROJECTEDP` | `INTEGER` | 0.0% | Source attribute `PROJECTEDP` (INTEGER; publisher has not released a separate field definition). |
| `TWDB_ID` | `VARCHAR` | 0.0% | Source attribute `TWDB_ID` (VARCHAR; publisher has not released a separate field definition). |
| `DATASOURCE` | `VARCHAR` | 0.0% | Source attribute `DATASOURCE` (VARCHAR; publisher has not released a separate field definition). |
| `SUBDMAPPED` | `INTEGER` | 0.0% | Source attribute `SUBDMAPPED` (INTEGER; publisher has not released a separate field definition). |
| `SUBDPLATTE` | `INTEGER` | 0.0% | Source attribute `SUBDPLATTE` (INTEGER; publisher has not released a separate field definition). |
| `SUBDPLATRE` | `INTEGER` | 0.0% | Source attribute `SUBDPLATRE` (INTEGER; publisher has not released a separate field definition). |
| `PLATDATERE` | `VARCHAR` | 34.3% | Source attribute `PLATDATERE` (VARCHAR; publisher has not released a separate field definition). |
| `PLATVOLUME` | `VARCHAR` | 35.47% | Source attribute `PLATVOLUME` (VARCHAR; publisher has not released a separate field definition). |
| `PLATPAGE` | `VARCHAR` | 35.47% | Source attribute `PLATPAGE` (VARCHAR; publisher has not released a separate field definition). |
| `NUMLOTS` | `INTEGER` | 0.0% | Source attribute `NUMLOTS` (INTEGER; publisher has not released a separate field definition). |
| `NUMOCCUPIE` | `INTEGER` | 0.0% | Source attribute `NUMOCCUPIE` (INTEGER; publisher has not released a separate field definition). |
| `N_COMM_WL` | `INTEGER` | 0.0% | Source attribute `N_COMM_WL` (INTEGER; publisher has not released a separate field definition). |
| `NUMWATERWE` | `INTEGER` | 0.0% | Source attribute `NUMWATERWE` (INTEGER; publisher has not released a separate field definition). |
| `N_COMM_WWL` | `INTEGER` | 0.0% | Source attribute `N_COMM_WWL` (INTEGER; publisher has not released a separate field definition). |
| `NUMSEPTICL` | `INTEGER` | 0.0% | Source attribute `NUMSEPTICL` (INTEGER; publisher has not released a separate field definition). |
| `NUMUNOCCUP` | `INTEGER` | 0.0% | Source attribute `NUMUNOCCUP` (INTEGER; publisher has not released a separate field definition). |
| `SUBDDRAINA` | `INTEGER` | 0.0% | Source attribute `SUBDDRAINA` (INTEGER; publisher has not released a separate field definition). |
| `SUBDUNPAVE` | `INTEGER` | 0.0% | Source attribute `SUBDUNPAVE` (INTEGER; publisher has not released a separate field definition). |
| `SUBDBADROA` | `INTEGER` | 0.0% | Source attribute `SUBDBADROA` (INTEGER; publisher has not released a separate field definition). |
| `SUBDELECTR` | `INTEGER` | 0.0% | Source attribute `SUBDELECTR` (INTEGER; publisher has not released a separate field definition). |
| `SUBDNOTES` | `VARCHAR` | 94.77% | Source attribute `SUBDNOTES` (VARCHAR; publisher has not released a separate field definition). |
| `SUBD_DATAS` | `VARCHAR` | 0.0% | Source attribute `SUBD_DATAS` (VARCHAR; publisher has not released a separate field definition). |
| `COMM_WATER` | `INTEGER` | 0.0% | Source attribute `COMM_WATER` (INTEGER; publisher has not released a separate field definition). |
| `PRIV_WELLW` | `INTEGER` | 0.0% | Source attribute `PRIV_WELLW` (INTEGER; publisher has not released a separate field definition). |
| `OTHERSUPPL` | `VARCHAR` | 99.42% | Source attribute `OTHERSUPPL` (VARCHAR; publisher has not released a separate field definition). |
| `WATERCOMMU` | `VARCHAR` | 22.67% | Source attribute `WATERCOMMU` (VARCHAR; publisher has not released a separate field definition). |
| `TYPECOMMUN` | `VARCHAR` | 100.0% | Source attribute `TYPECOMMUN` (VARCHAR; publisher has not released a separate field definition). |
| `NHEAD_SW` | `INTEGER` | 0.0% | Source attribute `NHEAD_SW` (INTEGER; publisher has not released a separate field definition). |
| `NHEAD_NSW` | `INTEGER` | 0.0% | Source attribute `NHEAD_NSW` (INTEGER; publisher has not released a separate field definition). |
| `NHEAD_SWO` | `INTEGER` | 0.0% | Source attribute `NHEAD_SWO` (INTEGER; publisher has not released a separate field definition). |
| `NHEAD_NSWO` | `INTEGER` | 0.0% | Source attribute `NHEAD_NSWO` (INTEGER; publisher has not released a separate field definition). |
| `NEARESTWAT` | `VARCHAR` | 98.84% | Source attribute `NEARESTWAT` (VARCHAR; publisher has not released a separate field definition). |
| `NOWATERPRO` | `INTEGER` | 0.0% | Source attribute `NOWATERPRO` (INTEGER; publisher has not released a separate field definition). |
| `H2OPOORQTY` | `INTEGER` | 0.0% | Source attribute `H2OPOORQTY` (INTEGER; publisher has not released a separate field definition). |
| `H2OPOORTST` | `INTEGER` | 0.0% | Source attribute `H2OPOORTST` (INTEGER; publisher has not released a separate field definition). |
| `NOWATERAVA` | `INTEGER` | 0.0% | Source attribute `NOWATERAVA` (INTEGER; publisher has not released a separate field definition). |
| `H2OPOORODR` | `INTEGER` | 0.0% | Source attribute `H2OPOORODR` (INTEGER; publisher has not released a separate field definition). |
| `NOT_ENG_W` | `INTEGER` | 0.0% | Source attribute `NOT_ENG_W` (INTEGER; publisher has not released a separate field definition). |
| `NOT_ENG_WT` | `VARCHAR` | 100.0% | Source attribute `NOT_ENG_WT` (VARCHAR; publisher has not released a separate field definition). |
| `WATERCOMME` | `VARCHAR` | 98.84% | Source attribute `WATERCOMME` (VARCHAR; publisher has not released a separate field definition). |
| `H2OPROJ` | `INTEGER` | 0.0% | Source attribute `H2OPROJ` (INTEGER; publisher has not released a separate field definition). |
| `H2OPROJBLD` | `VARCHAR` | 99.42% | Source attribute `H2OPROJBLD` (VARCHAR; publisher has not released a separate field definition). |
| `WATER_DATA` | `VARCHAR` | 0.0% | Source attribute `WATER_DATA` (VARCHAR; publisher has not released a separate field definition). |
| `WW_PUBLIC` | `INTEGER` | 0.0% | Source attribute `WW_PUBLIC` (INTEGER; publisher has not released a separate field definition). |
| `WW_PRIVATE` | `INTEGER` | 0.0% | Source attribute `WW_PRIVATE` (INTEGER; publisher has not released a separate field definition). |
| `WW_OTHER` | `VARCHAR` | 98.84% | Source attribute `WW_OTHER` (VARCHAR; publisher has not released a separate field definition). |
| `WWCOMMUNIT` | `VARCHAR` | 27.91% | Source attribute `WWCOMMUNIT` (VARCHAR; publisher has not released a separate field definition). |
| `NHEADSWW` | `INTEGER` | 0.0% | Source attribute `NHEADSWW` (INTEGER; publisher has not released a separate field definition). |
| `NHEADNSWW` | `INTEGER` | 0.0% | Source attribute `NHEADNSWW` (INTEGER; publisher has not released a separate field definition). |
| `NHEADSWWO` | `INTEGER` | 0.0% | Source attribute `NHEADSWWO` (INTEGER; publisher has not released a separate field definition). |
| `NHEADNSWWO` | `INTEGER` | 0.0% | Source attribute `NHEADNSWWO` (INTEGER; publisher has not released a separate field definition). |
| `NOWWPROBLE` | `INTEGER` | 0.0% | Source attribute `NOWWPROBLE` (INTEGER; publisher has not released a separate field definition). |
| `COMM_WW` | `INTEGER` | 0.0% | Source attribute `COMM_WW` (INTEGER; publisher has not released a separate field definition). |
| `PRIVATEWWD` | `INTEGER` | 0.0% | Source attribute `PRIVATEWWD` (INTEGER; publisher has not released a separate field definition). |
| `WWVERYHAZA` | `INTEGER` | 0.0% | Source attribute `WWVERYHAZA` (INTEGER; publisher has not released a separate field definition). |
| `WWSEVERE` | `INTEGER` | 0.0% | Source attribute `WWSEVERE` (INTEGER; publisher has not released a separate field definition). |
| `WWOCCASION` | `INTEGER` | 0.0% | Source attribute `WWOCCASION` (INTEGER; publisher has not released a separate field definition). |
| `WWCOMMENTS` | `VARCHAR` | 95.35% | Source attribute `WWCOMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `WWPROJECT` | `INTEGER` | 0.0% | Source attribute `WWPROJECT` (INTEGER; publisher has not released a separate field definition). |
| `WWPROJECTB` | `VARCHAR` | 99.42% | Source attribute `WWPROJECTB` (VARCHAR; publisher has not released a separate field definition). |
| `WWDONTKNOW` | `INTEGER` | 0.0% | Source attribute `WWDONTKNOW` (INTEGER; publisher has not released a separate field definition). |
| `WWNEWTREAT` | `INTEGER` | 0.0% | Source attribute `WWNEWTREAT` (INTEGER; publisher has not released a separate field definition). |
| `WWUPGRADEP` | `INTEGER` | 0.0% | Source attribute `WWUPGRADEP` (INTEGER; publisher has not released a separate field definition). |
| `WW_COL_BY` | `INTEGER` | 0.0% | Source attribute `WW_COL_BY` (INTEGER; publisher has not released a separate field definition). |
| `WW_DATASOU` | `VARCHAR` | 0.0% | Source attribute `WW_DATASOU` (VARCHAR; publisher has not released a separate field definition). |
| `SD_PLAT` | `VARCHAR` | 8.14% | Source attribute `SD_PLAT` (VARCHAR; publisher has not released a separate field definition). |
| `SD_RECORD` | `VARCHAR` | 8.72% | Source attribute `SD_RECORD` (VARCHAR; publisher has not released a separate field definition). |
| `SD_DATE` | `DATE` | 36.63% | Subdivision plat date parsed from upstream ArcGIS Unix epoch-ms into ISO `DATE` (109 non-null rows; source field `SD_DATE`). |
| `SD_VOLUME` | `VARCHAR` | 37.79% | Source attribute `SD_VOLUME` (VARCHAR; publisher has not released a separate field definition). |
| `SD_PAGE` | `VARCHAR` | 37.79% | Source attribute `SD_PAGE` (VARCHAR; publisher has not released a separate field definition). |
| `SD_OAGACRE` | `DOUBLE` | 0.0% | Source attribute `SD_OAGACRE` (DOUBLE; publisher has not released a separate field definition). |
| `SD_DRIVES` | `INTEGER` | 0.0% | Source attribute `SD_DRIVES` (INTEGER; publisher has not released a separate field definition). |
| `COLOR_CLAS` | `VARCHAR` | 0.0% | Source attribute `COLOR_CLAS` (VARCHAR; publisher has not released a separate field definition). |
| `ELPEP_NAME` | `VARCHAR` | 100.0% | Source attribute `ELPEP_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `ELPNAME` | `VARCHAR` | 100.0% | Source attribute `ELPNAME` (VARCHAR; publisher has not released a separate field definition). |
| `SUBID` | `INTEGER` | 0.0% | Source attribute `SUBID` (INTEGER; publisher has not released a separate field definition). |
| `ELPOAG` | `VARCHAR` | 100.0% | Source attribute `ELPOAG` (VARCHAR; publisher has not released a separate field definition). |
| `ELPNEEDED` | `VARCHAR` | 100.0% | Source attribute `ELPNEEDED` (VARCHAR; publisher has not released a separate field definition). |
| `ELPLOCATIO` | `VARCHAR` | 100.0% | Source attribute `ELPLOCATIO` (VARCHAR; publisher has not released a separate field definition). |
| `ELPACRES` | `INTEGER` | 0.0% | Source attribute `ELPACRES` (INTEGER; publisher has not released a separate field definition). |
| `ELPLOTS` | `INTEGER` | 0.0% | Source attribute `ELPLOTS` (INTEGER; publisher has not released a separate field definition). |
| `ELPAVG_SIZ` | `INTEGER` | 0.0% | Source attribute `ELPAVG_SIZ` (INTEGER; publisher has not released a separate field definition). |
| `ELPOCC_LOT` | `INTEGER` | 0.0% | Source attribute `ELPOCC_LOT` (INTEGER; publisher has not released a separate field definition). |
| `ELPPCTOCCL` | `INTEGER` | 0.0% | Source attribute `ELPPCTOCCL` (INTEGER; publisher has not released a separate field definition). |
| `ELPPOPULAT` | `INTEGER` | 0.0% | Source attribute `ELPPOPULAT` (INTEGER; publisher has not released a separate field definition). |
| `ELPDWELLIN` | `INTEGER` | 0.0% | Source attribute `ELPDWELLIN` (INTEGER; publisher has not released a separate field definition). |
| `ELPDWELL_A` | `INTEGER` | 0.0% | Source attribute `ELPDWELL_A` (INTEGER; publisher has not released a separate field definition). |
| `ELPDET_DWE` | `INTEGER` | 0.0% | Source attribute `ELPDET_DWE` (INTEGER; publisher has not released a separate field definition). |
| `ELPDET_COS` | `INTEGER` | 0.0% | Source attribute `ELPDET_COS` (INTEGER; publisher has not released a separate field definition). |
| `ELPDET_PCT` | `INTEGER` | 0.0% | Source attribute `ELPDET_PCT` (INTEGER; publisher has not released a separate field definition). |
| `ELPDIL_DWE` | `INTEGER` | 0.0% | Source attribute `ELPDIL_DWE` (INTEGER; publisher has not released a separate field definition). |
| `ELPDIL_COS` | `INTEGER` | 0.0% | Source attribute `ELPDIL_COS` (INTEGER; publisher has not released a separate field definition). |
| `ELPDIL_PCT` | `INTEGER` | 0.0% | Source attribute `ELPDIL_PCT` (INTEGER; publisher has not released a separate field definition). |
| `ELPTOT_COS` | `INTEGER` | 0.0% | Source attribute `ELPTOT_COS` (INTEGER; publisher has not released a separate field definition). |
| `ELPWATER` | `INTEGER` | 0.0% | Source attribute `ELPWATER` (INTEGER; publisher has not released a separate field definition). |
| `ELPWATER_C` | `INTEGER` | 0.0% | Source attribute `ELPWATER_C` (INTEGER; publisher has not released a separate field definition). |
| `ELPSEWER` | `INTEGER` | 0.0% | Source attribute `ELPSEWER` (INTEGER; publisher has not released a separate field definition). |
| `ELPSEWER_C` | `INTEGER` | 0.0% | Source attribute `ELPSEWER_C` (INTEGER; publisher has not released a separate field definition). |
| `ELPPAVING` | `INTEGER` | 0.0% | Source attribute `ELPPAVING` (INTEGER; publisher has not released a separate field definition). |
| `ELPOVERLAY` | `INTEGER` | 0.0% | Source attribute `ELPOVERLAY` (INTEGER; publisher has not released a separate field definition). |
| `ELPENG_COS` | `INTEGER` | 0.0% | Source attribute `ELPENG_COS` (INTEGER; publisher has not released a separate field definition). |
| `ELPCST_BEI` | `INTEGER` | 0.0% | Source attribute `ELPCST_BEI` (INTEGER; publisher has not released a separate field definition). |
| `ELPCST_BEA` | `INTEGER` | 0.0% | Source attribute `ELPCST_BEA` (INTEGER; publisher has not released a separate field definition). |
| `ELPNEEDS_S` | `INTEGER` | 0.0% | Source attribute `ELPNEEDS_S` (INTEGER; publisher has not released a separate field definition). |
| `ELPOAGNAME` | `VARCHAR` | 100.0% | Source attribute `ELPOAGNAME` (VARCHAR; publisher has not released a separate field definition). |
| `COLONIA_NM` | `VARCHAR` | 0.0% | Source attribute `COLONIA_NM` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `EST_POP` | `INTEGER` | 0.0% | Source attribute `EST_POP` (INTEGER; publisher has not released a separate field definition). |
| `IS_PLATTED` | `VARCHAR` | 0.0% | Source attribute `IS_PLATTED` (VARCHAR; publisher has not released a separate field definition). |
| `PLATTING_C` | `VARCHAR` | 67.44% | Source attribute `PLATTING_C` (VARCHAR; publisher has not released a separate field definition). |
| `PROMOTORAS` | `VARCHAR` | 0.0% | Source attribute `PROMOTORAS` (VARCHAR; publisher has not released a separate field definition). |
| `HEALTH_SHO` | `VARCHAR` | 0.0% | Source attribute `HEALTH_SHO` (VARCHAR; publisher has not released a separate field definition). |
| `HEALTH_CAR` | `VARCHAR` | 98.84% | Source attribute `HEALTH_CAR` (VARCHAR; publisher has not released a separate field definition). |
| `AM_CLINIC_` | `VARCHAR` | 0.0% | Source attribute `AM_CLINIC_` (VARCHAR; publisher has not released a separate field definition). |
| `PUBLIC_DIS` | `VARCHAR` | 0.0% | Source attribute `PUBLIC_DIS` (VARCHAR; publisher has not released a separate field definition). |
| `ALL_LOTS_P` | `VARCHAR` | 0.0% | Source attribute `ALL_LOTS_P` (VARCHAR; publisher has not released a separate field definition). |
| `PRIV_WELL` | `VARCHAR` | 0.0% | Source attribute `PRIV_WELL` (VARCHAR; publisher has not released a separate field definition). |
| `HAULED_IN` | `VARCHAR` | 0.0% | Source attribute `HAULED_IN` (VARCHAR; publisher has not released a separate field definition). |
| `WW_COLLECT` | `VARCHAR` | 0.0% | Source attribute `WW_COLLECT` (VARCHAR; publisher has not released a separate field definition). |
| `INADEQUATE` | `VARCHAR` | 0.0% | Source attribute `INADEQUATE` (VARCHAR; publisher has not released a separate field definition). |
| `TRASH_COLL` | `VARCHAR` | 0.0% | Source attribute `TRASH_COLL` (VARCHAR; publisher has not released a separate field definition). |
| `RAINFALL_F` | `VARCHAR` | 0.0% | Source attribute `RAINFALL_F` (VARCHAR; publisher has not released a separate field definition). |
| `IN_FLOODPL` | `VARCHAR` | 0.0% | Source attribute `IN_FLOODPL` (VARCHAR; publisher has not released a separate field definition). |
| `RDS_PASSAB` | `VARCHAR` | 0.0% | Source attribute `RDS_PASSAB` (VARCHAR; publisher has not released a separate field definition). |
| `RDS_PAVED` | `VARCHAR` | 0.0% | Source attribute `RDS_PAVED` (VARCHAR; publisher has not released a separate field definition). |
| `INFRASTRUC` | `VARCHAR` | 79.65% | Source attribute `INFRASTRUC` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Converted `SD_DATE` from raw ArcGIS Unix epoch-milliseconds (`DOUBLE`) to clean ISO `DATE` (matching `PLATDATERE`, e.g., `1947-04-21`).
- Corrected collection description row count from `213` to the exact `172` Cameron County colonias polygons present in the 2020 OAG inventory.
- Upstream `DATASOURCE` and `SUBD_DATAS` fields store undecoded legacy 20-character digit flag strings (e.g., `11111111111111111111`) from the TWDB/OAG database.

## License & Provenance

- **Producer:** Texas Office of the Attorney General / TWDB
- **Upstream source:** [https://www.texasattorneygeneral.gov/divisions/colonias-prevention](https://www.texasattorneygeneral.gov/divisions/colonias-prevention)
- **License:** `other` ([Terms of Use](https://www.texasattorneygeneral.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
