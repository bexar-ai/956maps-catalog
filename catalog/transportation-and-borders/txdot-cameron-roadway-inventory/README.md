# TxDOT Roadway Inventory Network (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-cameron-roadway-inventory/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Department of Transportation (TxDOT) official Roadway Inventory centerlines in Cameron County, Texas, with functional classification, lane counts, speed limits, surface width, highway system designations, AADT, and truck percentages.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-roadway-inventory/txdot-cameron-roadway-inventory.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `REC` | `INTEGER` | 0.0% | Source attribute `REC` (INTEGER; publisher has not released a separate field definition). |
| `RIA_RTE_ID` | `VARCHAR` | 0.0% | Source attribute `RIA_RTE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `RTE_GRID` | `INTEGER` | 0.0% | Source attribute `RTE_GRID` (INTEGER; publisher has not released a separate field definition). |
| `GID` | `INTEGER` | 0.0% | Source attribute `GID` (INTEGER; publisher has not released a separate field definition). |
| `FRM_DFO` | `DOUBLE` | 0.0% | Source attribute `FRM_DFO` (DOUBLE; publisher has not released a separate field definition). |
| `TO_DFO` | `DOUBLE` | 0.0% | Source attribute `TO_DFO` (DOUBLE; publisher has not released a separate field definition). |
| `C_SEC` | `VARCHAR` | 10.13% | Source attribute `C_SEC` (VARCHAR; publisher has not released a separate field definition). |
| `CON` | `VARCHAR` | 10.13% | Source attribute `CON` (VARCHAR; publisher has not released a separate field definition). |
| `SEC` | `DOUBLE` | 10.13% | Source attribute `SEC` (DOUBLE; publisher has not released a separate field definition). |
| `BMP` | `DOUBLE` | 10.13% | Source attribute `BMP` (DOUBLE; publisher has not released a separate field definition). |
| `EMP` | `DOUBLE` | 10.13% | Source attribute `EMP` (DOUBLE; publisher has not released a separate field definition). |
| `HWY` | `VARCHAR` | 72.86% | Source attribute `HWY` (VARCHAR; publisher has not released a separate field definition). |
| `HSYS` | `VARCHAR` | 0.0% | Source attribute `HSYS` (VARCHAR; publisher has not released a separate field definition). |
| `HNUM` | `VARCHAR` | 72.86% | Source attribute `HNUM` (VARCHAR; publisher has not released a separate field definition). |
| `HSUF` | `VARCHAR` | 92.12% | Source attribute `HSUF` (VARCHAR; publisher has not released a separate field definition). |
| `RDBD_ID` | `VARCHAR` | 0.0% | Source attribute `RDBD_ID` (VARCHAR; publisher has not released a separate field definition). |
| `FRM_NBR` | `DOUBLE` | 74.09% | Source attribute `FRM_NBR` (DOUBLE; publisher has not released a separate field definition). |
| `FRM_SUF` | `VARCHAR` | 99.74% | Source attribute `FRM_SUF` (VARCHAR; publisher has not released a separate field definition). |
| `FRM_NUM` | `VARCHAR` | 74.09% | Source attribute `FRM_NUM` (VARCHAR; publisher has not released a separate field definition). |
| `FRM_DISP` | `DOUBLE` | 74.09% | Source attribute `FRM_DISP` (DOUBLE; publisher has not released a separate field definition). |
| `TO_NBR` | `DOUBLE` | 74.09% | Source attribute `TO_NBR` (DOUBLE; publisher has not released a separate field definition). |
| `TO_SUF` | `VARCHAR` | 99.74% | Source attribute `TO_SUF` (VARCHAR; publisher has not released a separate field definition). |
| `TO_NUM` | `VARCHAR` | 74.09% | Source attribute `TO_NUM` (VARCHAR; publisher has not released a separate field definition). |
| `TO_DISP` | `DOUBLE` | 74.09% | Source attribute `TO_DISP` (DOUBLE; publisher has not released a separate field definition). |
| `DIR_TRAV` | `INTEGER` | 100.0% | Source attribute `DIR_TRAV` (INTEGER; publisher has not released a separate field definition). |
| `STE_NAM` | `VARCHAR` | 25.75% | Source attribute `STE_NAM` (VARCHAR; publisher has not released a separate field definition). |
| `DI` | `INTEGER` | 0.0% | Source attribute `DI` (INTEGER; publisher has not released a separate field definition). |
| `CO` | `INTEGER` | 0.0% | Source attribute `CO` (INTEGER; publisher has not released a separate field definition). |
| `CITY` | `INTEGER` | 0.0% | Source attribute `CITY` (INTEGER; publisher has not released a separate field definition). |
| `MPA` | `INTEGER` | 0.0% | Source attribute `MPA` (INTEGER; publisher has not released a separate field definition). |
| `UAN` | `INTEGER` | 0.0% | Source attribute `UAN` (INTEGER; publisher has not released a separate field definition). |
| `UAN_HPMS` | `INTEGER` | 0.0% | Source attribute `UAN_HPMS` (INTEGER; publisher has not released a separate field definition). |
| `RU` | `INTEGER` | 0.0% | Source attribute `RU` (INTEGER; publisher has not released a separate field definition). |
| `MSA_CNTY` | `DOUBLE` | 76.79% | Source attribute `MSA_CNTY` (DOUBLE; publisher has not released a separate field definition). |
| `MAINT_DIS` | `DOUBLE` | 74.46% | Source attribute `MAINT_DIS` (DOUBLE; publisher has not released a separate field definition). |
| `MNT_SEC` | `DOUBLE` | 74.46% | Source attribute `MNT_SEC` (DOUBLE; publisher has not released a separate field definition). |
| `ADMIN` | `INTEGER` | 0.0% | Source attribute `ADMIN` (INTEGER; publisher has not released a separate field definition). |
| `RDWAY_MAINT_AGCY` | `DOUBLE` | 0.13% | Source attribute `RDWAY_MAINT_AGCY` (DOUBLE; publisher has not released a separate field definition). |
| `F_SYSTEM` | `INTEGER` | 0.0% | Source attribute `F_SYSTEM` (INTEGER; publisher has not released a separate field definition). |
| `RU_F_SYSTEM` | `VARCHAR` | 0.0% | Source attribute `RU_F_SYSTEM` (VARCHAR; publisher has not released a separate field definition). |
| `SEC_NHS` | `INTEGER` | 0.0% | Source attribute `SEC_NHS` (INTEGER; publisher has not released a separate field definition). |
| `SEC_NHS_APRV_DT` | `DOUBLE` | 78.89% | Source attribute `SEC_NHS_APRV_DT` (DOUBLE; publisher has not released a separate field definition). |
| `SEC_STR` | `INTEGER` | 0.0% | Source attribute `SEC_STR` (INTEGER; publisher has not released a separate field definition). |
| `SEC_TRUNK` | `DOUBLE` | 98.94% | Source attribute `SEC_TRUNK` (DOUBLE; publisher has not released a separate field definition). |
| `SEC_TRK` | `DOUBLE` | 95.34% | Source attribute `SEC_TRK` (DOUBLE; publisher has not released a separate field definition). |
| `SEC_HAZ` | `INTEGER` | 100.0% | Source attribute `SEC_HAZ` (INTEGER; publisher has not released a separate field definition). |
| `SEC_EVAC` | `DOUBLE` | 91.96% | Source attribute `SEC_EVAC` (DOUBLE; publisher has not released a separate field definition). |
| `SEC_NFH` | `INTEGER` | 100.0% | Source attribute `SEC_NFH` (INTEGER; publisher has not released a separate field definition). |
| `SEC_STM` | `DOUBLE` | 96.23% | Source attribute `SEC_STM` (DOUBLE; publisher has not released a separate field definition). |
| `SEC_TTT` | `INTEGER` | 100.0% | Source attribute `SEC_TTT` (INTEGER; publisher has not released a separate field definition). |
| `SEC_PARK` | `INTEGER` | 100.0% | Source attribute `SEC_PARK` (INTEGER; publisher has not released a separate field definition). |
| `SEC_BIC` | `INTEGER` | 100.0% | Source attribute `SEC_BIC` (INTEGER; publisher has not released a separate field definition). |
| `TOP100ID` | `DOUBLE` | 91.8% | Source attribute `TOP100ID` (DOUBLE; publisher has not released a separate field definition). |
| `NHFN` | `DOUBLE` | 97.85% | Source attribute `NHFN` (DOUBLE; publisher has not released a separate field definition). |
| `HWY_STAT` | `INTEGER` | 0.0% | Source attribute `HWY_STAT` (INTEGER; publisher has not released a separate field definition). |
| `SPD_MAX` | `DOUBLE` | 72.99% | Source attribute `SPD_MAX` (DOUBLE; publisher has not released a separate field definition). |
| `ALT_SPD_LMT` | `INTEGER` | 100.0% | Source attribute `ALT_SPD_LMT` (INTEGER; publisher has not released a separate field definition). |
| `ALT_SPD_LMT_TYPE` | `INTEGER` | 100.0% | Source attribute `ALT_SPD_LMT_TYPE` (INTEGER; publisher has not released a separate field definition). |
| `SCHOOL_ZN` | `INTEGER` | 100.0% | Source attribute `SCHOOL_ZN` (INTEGER; publisher has not released a separate field definition). |
| `TOLL_NM` | `VARCHAR` | 98.46% | Source attribute `TOLL_NM` (VARCHAR; publisher has not released a separate field definition). |
| `TOLL_HPMS_ID` | `VARCHAR` | 98.46% | Source attribute `TOLL_HPMS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `TOLL_FACILITY_TYPE` | `VARCHAR` | 98.46% | Source attribute `TOLL_FACILITY_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `TOLL_CHRG_TYPE` | `DOUBLE` | 98.46% | Source attribute `TOLL_CHRG_TYPE` (DOUBLE; publisher has not released a separate field definition). |
| `TOLL_LANES` | `DOUBLE` | 98.46% | Source attribute `TOLL_LANES` (DOUBLE; publisher has not released a separate field definition). |
| `PEAK_DRCT_TOLL` | `INTEGER` | 100.0% | Source attribute `PEAK_DRCT_TOLL` (INTEGER; publisher has not released a separate field definition). |
| `MNGD_LANE_TYPE` | `INTEGER` | 100.0% | Source attribute `MNGD_LANE_TYPE` (INTEGER; publisher has not released a separate field definition). |
| `MNGD_LANE_OPRN_TYPE` | `INTEGER` | 100.0% | Source attribute `MNGD_LANE_OPRN_TYPE` (INTEGER; publisher has not released a separate field definition). |
| `MNGD_LANES` | `INTEGER` | 100.0% | Source attribute `MNGD_LANES` (INTEGER; publisher has not released a separate field definition). |
| `HWY_DES` | `INTEGER` | 0.0% | Source attribute `HWY_DES` (INTEGER; publisher has not released a separate field definition). |
| `ACES_CTRL` | `DOUBLE` | 72.99% | Source attribute `ACES_CTRL` (DOUBLE; publisher has not released a separate field definition). |
| `BRDG_STRUC_NBR` | `VARCHAR` | 97.87% | Source attribute `BRDG_STRUC_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `MULT_MOD_FCLTY` | `INTEGER` | 100.0% | Source attribute `MULT_MOD_FCLTY` (INTEGER; publisher has not released a separate field definition). |
| `MED_TYPE` | `DOUBLE` | 72.99% | Source attribute `MED_TYPE` (DOUBLE; publisher has not released a separate field definition). |
| `MED_WID` | `DOUBLE` | 72.99% | Source attribute `MED_WID` (DOUBLE; publisher has not released a separate field definition). |
| `NUM_LANES` | `INTEGER` | 0.0% | Source attribute `NUM_LANES` (INTEGER; publisher has not released a separate field definition). |
| `CLMB_PS_LANE` | `INTEGER` | 100.0% | Source attribute `CLMB_PS_LANE` (INTEGER; publisher has not released a separate field definition). |
| `ACCEL_DECEL_LANE` | `DOUBLE` | 72.99% | Source attribute `ACCEL_DECEL_LANE` (DOUBLE; publisher has not released a separate field definition). |
| `ROW_MIN` | `DOUBLE` | 73.53% | Source attribute `ROW_MIN` (DOUBLE; publisher has not released a separate field definition). |
| `RB_WID` | `DOUBLE` | 72.99% | Source attribute `RB_WID` (DOUBLE; publisher has not released a separate field definition). |
| `PV_RB_WID` | `DOUBLE` | 73.06% | Source attribute `PV_RB_WID` (DOUBLE; publisher has not released a separate field definition). |
| `SUR_W` | `DOUBLE` | 72.99% | Source attribute `SUR_W` (DOUBLE; publisher has not released a separate field definition). |
| `S_TYPE_I` | `DOUBLE` | 72.99% | Source attribute `S_TYPE_I` (DOUBLE; publisher has not released a separate field definition). |
| `S_WID_I` | `DOUBLE` | 72.99% | Source attribute `S_WID_I` (DOUBLE; publisher has not released a separate field definition). |
| `S_USE_I` | `DOUBLE` | 72.99% | Source attribute `S_USE_I` (DOUBLE; publisher has not released a separate field definition). |
| `S_TYPE_O` | `DOUBLE` | 72.99% | Source attribute `S_TYPE_O` (DOUBLE; publisher has not released a separate field definition). |
| `S_WID_O` | `DOUBLE` | 72.99% | Source attribute `S_WID_O` (DOUBLE; publisher has not released a separate field definition). |
| `S_USE_O` | `DOUBLE` | 72.99% | Source attribute `S_USE_O` (DOUBLE; publisher has not released a separate field definition). |
| `CURB_L` | `DOUBLE` | 72.99% | Source attribute `CURB_L` (DOUBLE; publisher has not released a separate field definition). |
| `CURB_R` | `DOUBLE` | 72.99% | Source attribute `CURB_R` (DOUBLE; publisher has not released a separate field definition). |
| `BASE_TP` | `DOUBLE` | 72.99% | Source attribute `BASE_TP` (DOUBLE; publisher has not released a separate field definition). |
| `SRF_TYPE` | `DOUBLE` | 72.99% | Source attribute `SRF_TYPE` (DOUBLE; publisher has not released a separate field definition). |
| `SURF_TREAT_CODE` | `DOUBLE` | 74.5% | Source attribute `SURF_TREAT_CODE` (DOUBLE; publisher has not released a separate field definition). |
| `SURF_TREAT_THICK` | `DOUBLE` | 74.5% | Source attribute `SURF_TREAT_THICK` (DOUBLE; publisher has not released a separate field definition). |
| `SURF_TREAT_YEAR` | `DOUBLE` | 97.57% | Source attribute `SURF_TREAT_YEAR` (DOUBLE; publisher has not released a separate field definition). |
| `TRF_STA_ID` | `VARCHAR` | 0.0% | Source attribute `TRF_STA_ID` (VARCHAR; publisher has not released a separate field definition). |
| `ADT_YEAR` | `INTEGER` | 0.0% | Source attribute `ADT_YEAR` (INTEGER; publisher has not released a separate field definition). |
| `ADT_CUR` | `INTEGER` | 0.0% | Source attribute `ADT_CUR` (INTEGER; publisher has not released a separate field definition). |
| `K_FAC` | `DOUBLE` | 0.13% | Source attribute `K_FAC` (DOUBLE; publisher has not released a separate field definition). |
| `D_FAC` | `DOUBLE` | 0.13% | Source attribute `D_FAC` (DOUBLE; publisher has not released a separate field definition). |
| `TRK_AADT_PCT` | `DOUBLE` | 0.13% | Source attribute `TRK_AADT_PCT` (DOUBLE; publisher has not released a separate field definition). |
| `PCT_SADT` | `DOUBLE` | 0.13% | Source attribute `PCT_SADT` (DOUBLE; publisher has not released a separate field definition). |
| `PCT_CADT` | `DOUBLE` | 0.13% | Source attribute `PCT_CADT` (DOUBLE; publisher has not released a separate field definition). |
| `AADT_TRUCKS` | `DOUBLE` | 0.13% | Source attribute `AADT_TRUCKS` (DOUBLE; publisher has not released a separate field definition). |
| `AADT_SINGLE_UNIT` | `DOUBLE` | 0.13% | Source attribute `AADT_SINGLE_UNIT` (DOUBLE; publisher has not released a separate field definition). |
| `AADT_COMBINATION` | `DOUBLE` | 0.13% | Source attribute `AADT_COMBINATION` (DOUBLE; publisher has not released a separate field definition). |
| `TRK_DHV_PCT` | `DOUBLE` | 0.04% | Source attribute `TRK_DHV_PCT` (DOUBLE; publisher has not released a separate field definition). |
| `PCT_SDHV` | `DOUBLE` | 0.04% | Source attribute `PCT_SDHV` (DOUBLE; publisher has not released a separate field definition). |
| `PCT_CDHV` | `DOUBLE` | 0.04% | Source attribute `PCT_CDHV` (DOUBLE; publisher has not released a separate field definition). |
| `FLEX_ESAL` | `DOUBLE` | 73.53% | Source attribute `FLEX_ESAL` (DOUBLE; publisher has not released a separate field definition). |
| `RIGID_ESAL` | `DOUBLE` | 73.53% | Source attribute `RIGID_ESAL` (DOUBLE; publisher has not released a separate field definition). |
| `ATH_100` | `DOUBLE` | 73.53% | Source attribute `ATH_100` (DOUBLE; publisher has not released a separate field definition). |
| `ATH_PCT` | `DOUBLE` | 73.53% | Source attribute `ATH_PCT` (DOUBLE; publisher has not released a separate field definition). |
| `HY_1` | `DOUBLE` | 73.09% | Source attribute `HY_1` (DOUBLE; publisher has not released a separate field definition). |
| `HY_2` | `DOUBLE` | 73.1% | Source attribute `HY_2` (DOUBLE; publisher has not released a separate field definition). |
| `HY_3` | `DOUBLE` | 73.2% | Source attribute `HY_3` (DOUBLE; publisher has not released a separate field definition). |
| `HY_4` | `DOUBLE` | 73.4% | Source attribute `HY_4` (DOUBLE; publisher has not released a separate field definition). |
| `HY_5` | `DOUBLE` | 75.98% | Source attribute `HY_5` (DOUBLE; publisher has not released a separate field definition). |
| `HY_6` | `DOUBLE` | 76.0% | Source attribute `HY_6` (DOUBLE; publisher has not released a separate field definition). |
| `HY_7` | `DOUBLE` | 76.42% | Source attribute `HY_7` (DOUBLE; publisher has not released a separate field definition). |
| `HY_8` | `DOUBLE` | 76.84% | Source attribute `HY_8` (DOUBLE; publisher has not released a separate field definition). |
| `HY_9` | `DOUBLE` | 76.95% | Source attribute `HY_9` (DOUBLE; publisher has not released a separate field definition). |
| `DESGN_YR` | `INTEGER` | 0.0% | Source attribute `DESGN_YR` (INTEGER; publisher has not released a separate field definition). |
| `AADT_DESGN` | `INTEGER` | 0.0% | Source attribute `AADT_DESGN` (INTEGER; publisher has not released a separate field definition). |
| `HPMSID` | `VARCHAR` | 92.55% | Source attribute `HPMSID` (VARCHAR; publisher has not released a separate field definition). |
| `RT_TURN_LANE` | `DOUBLE` | 99.97% | Source attribute `RT_TURN_LANE` (DOUBLE; publisher has not released a separate field definition). |
| `LT_TURN_LANE` | `DOUBLE` | 99.97% | Source attribute `LT_TURN_LANE` (DOUBLE; publisher has not released a separate field definition). |
| `LANE_WIDTH` | `DOUBLE` | 72.99% | Source attribute `LANE_WIDTH` (DOUBLE; publisher has not released a separate field definition). |
| `CRACK_PCT` | `INTEGER` | 100.0% | Source attribute `CRACK_PCT` (INTEGER; publisher has not released a separate field definition). |
| `LEN_SEC` | `DOUBLE` | 0.0% | Source attribute `LEN_SEC` (DOUBLE; publisher has not released a separate field definition). |
| `LN_MILES` | `DOUBLE` | 0.0% | Source attribute `LN_MILES` (DOUBLE; publisher has not released a separate field definition). |
| `DVMT` | `DOUBLE` | 0.0% | Source attribute `DVMT` (DOUBLE; publisher has not released a separate field definition). |
| `DTRKVMT` | `DOUBLE` | 0.13% | Source attribute `DTRKVMT` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation (TxDOT)
- **Upstream source:** [https://gis-txdot.opendata.arcgis.com/](https://gis-txdot.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://www.txdot.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
