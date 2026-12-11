# TxDOT National Bridge Inventory — SNBI (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-cameron-bridges-snbi/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Department of Transportation (TxDOT) Specifications for the National Bridge Inventory (SNBI) structures across Cameron County, Texas (359 bridges including the Queen Isabella Memorial Causeway, Arroyo Colorado crossings, resaca/canal bridges, and international bridge approaches) with condition ratings and construction year.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-bridges-snbi/txdot-cameron-bridges-snbi.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `ID01_BRDG_NBR` | `VARCHAR` | 0.0% | Source attribute `ID01_BRDG_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `ID02_BRDG_NM` | `VARCHAR` | 39.28% | Source attribute `ID02_BRDG_NM` (VARCHAR; publisher has not released a separate field definition). |
| `ID03_PREV_BRDG_NBR` | `VARCHAR` | 28.69% | Source attribute `ID03_PREV_BRDG_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `FACLTY_CARRD_BY_STRUC` | `VARCHAR` | 0.0% | Source attribute `FACLTY_CARRD_BY_STRUC` (VARCHAR; publisher has not released a separate field definition). |
| `FEAT_CROSSED` | `VARCHAR` | 0.0% | Source attribute `FEAT_CROSSED` (VARCHAR; publisher has not released a separate field definition). |
| `BRDG_DESC` | `VARCHAR` | 0.0% | Source attribute `BRDG_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `TXDOT_CNTY_CD` | `VARCHAR` | 0.0% | Source attribute `TXDOT_CNTY_CD` (VARCHAR; publisher has not released a separate field definition). |
| `TXDOT_CNTY_DESC` | `VARCHAR` | 0.0% | Source attribute `TXDOT_CNTY_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `L03_PLC_CD` | `VARCHAR` | 0.0% | Source attribute `L03_PLC_CD` (VARCHAR; publisher has not released a separate field definition). |
| `L04_HWY_AGCY_DIST_CD` | `VARCHAR` | 0.0% | Source attribute `L04_HWY_AGCY_DIST_CD` (VARCHAR; publisher has not released a separate field definition). |
| `L04_HWY_AGCY_DIST_DESC` | `VARCHAR` | 0.0% | Source attribute `L04_HWY_AGCY_DIST_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `L07_BRDR_BRDG_NBR` | `VARCHAR` | 0.0% | Source attribute `L07_BRDR_BRDG_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `L08_BRDR_BRDG_STATE_CTRY_CD` | `DOUBLE` | 100.0% | Source attribute `L08_BRDR_BRDG_STATE_CTRY_CD` (INTEGER; publisher has not released a separate field definition). |
| `L09_BRDR_BRDG_INSP_RSPNBL_CD` | `VARCHAR` | 98.61% | Source attribute `L09_BRDR_BRDG_INSP_RSPNBL_CD` (VARCHAR; publisher has not released a separate field definition). |
| `L10_BRDR_BRDG_DSGNAT_LD_ST_CD` | `VARCHAR` | 98.61% | Source attribute `L10_BRDR_BRDG_DSGNAT_LD_ST_CD` (VARCHAR; publisher has not released a separate field definition). |
| `L11_BRDG_LOCN` | `VARCHAR` | 0.28% | Source attribute `L11_BRDG_LOCN` (VARCHAR; publisher has not released a separate field definition). |
| `L12_MPO_CD` | `VARCHAR` | 28.69% | Source attribute `L12_MPO_CD` (VARCHAR; publisher has not released a separate field definition). |
| `L12_MPO_DESC` | `VARCHAR` | 28.69% | Source attribute `L12_MPO_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `CSJ_WHEN_BLT` | `VARCHAR` | 0.0% | Source attribute `CSJ_WHEN_BLT` (VARCHAR; publisher has not released a separate field definition). |
| `CL01_OWNR_CD` | `VARCHAR` | 0.0% | Source attribute `CL01_OWNR_CD` (VARCHAR; publisher has not released a separate field definition). |
| `CL02_MAINT_RSPNBL_CD` | `VARCHAR` | 0.0% | Source attribute `CL02_MAINT_RSPNBL_CD` (VARCHAR; publisher has not released a separate field definition). |
| `MAINT_SECT_NBR` | `VARCHAR` | 28.13% | Source attribute `MAINT_SECT_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `CL03_FED_TRIBAL_LND_ACCESS_CD` | `VARCHAR` | 0.28% | Source attribute `CL03_FED_TRIBAL_LND_ACCESS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `CL04_HIST_SIG_CD` | `VARCHAR` | 0.28% | Source attribute `CL04_HIST_SIG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `CL05_TOLL_CD` | `VARCHAR` | 0.28% | Source attribute `CL05_TOLL_CD` (VARCHAR; publisher has not released a separate field definition). |
| `CL06_EMRG_EVAC_DSGNAT_CD` | `VARCHAR` | 28.69% | Source attribute `CL06_EMRG_EVAC_DSGNAT_CD` (VARCHAR; publisher has not released a separate field definition). |
| `LAND_LOCKED` | `VARCHAR` | 98.89% | Source attribute `LAND_LOCKED` (VARCHAR; publisher has not released a separate field definition). |
| `SYS_DSGNAT_CD` | `VARCHAR` | 0.0% | Source attribute `SYS_DSGNAT_CD` (VARCHAR; publisher has not released a separate field definition). |
| `PS011_LD_POST_STAT_STRUC_CD` | `VARCHAR` | 0.0% | Source attribute `PS011_LD_POST_STAT_STRUC_CD` (VARCHAR; publisher has not released a separate field definition). |
| `PS012_LD_POST_STAT_RSTRNCN_CD` | `VARCHAR` | 0.28% | Source attribute `PS012_LD_POST_STAT_RSTRNCN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `PS01_LD_POST_STAT_CURR_CD` | `VARCHAR` | 0.0% | Source attribute `PS01_LD_POST_STAT_CURR_CD` (VARCHAR; publisher has not released a separate field definition). |
| `PS02_POST_STAT_CHNG_DT` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `PS02_POST_STAT_CHNG_DT` (BIGINT; publisher has not released a separate field definition). |
| `RH01_BRDG_RLG_CD` | `VARCHAR` | 0.28% | Source attribute `RH01_BRDG_RLG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `RH02_TRNS_CD` | `VARCHAR` | 0.28% | Source attribute `RH02_TRNS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `G01_NBIS_BRDG_LNGTH` | `DOUBLE` | 0.28% | Source attribute `G01_NBIS_BRDG_LNGTH` (DOUBLE; publisher has not released a separate field definition). |
| `G02_TOT_BRDG_LNGTH` | `DOUBLE` | 0.28% | Total bridge length in **feet** (FHWA SNBI). |
| `G03_MAX_SPAN_LNGTH` | `DOUBLE` | 0.28% | Source attribute `G03_MAX_SPAN_LNGTH` (DOUBLE; publisher has not released a separate field definition). |
| `G04_MIN_SPAN_LNGTH` | `DOUBLE` | 28.69% | Source attribute `G04_MIN_SPAN_LNGTH` (DOUBLE; publisher has not released a separate field definition). |
| `G05_BRDG_WDTH_OUT_OUT` | `DOUBLE` | 0.28% | Out-to-out bridge deck width in **feet** (`999.0` = SNBI max-code cap). |
| `G06_BRDG_WDTH_CURB_CURB` | `DOUBLE` | 0.28% | Curb-to-curb roadway width in **feet** (FHWA SNBI). |
| `G07_LT_CURB_SDWALK_WDTH` | `DOUBLE` | 0.28% | Source attribute `G07_LT_CURB_SDWALK_WDTH` (DOUBLE; publisher has not released a separate field definition). |
| `G08_RT_CURB_SDWALK_WDTH` | `DOUBLE` | 0.28% | Source attribute `G08_RT_CURB_SDWALK_WDTH` (DOUBLE; publisher has not released a separate field definition). |
| `G09_APRCH_RDWAY_WIDTH` | `DOUBLE` | 0.28% | Source attribute `G09_APRCH_RDWAY_WIDTH` (DOUBLE; publisher has not released a separate field definition). |
| `G10_BRDG_MDN` | `VARCHAR` | 0.28% | Source attribute `G10_BRDG_MDN` (VARCHAR; publisher has not released a separate field definition). |
| `G11_SKEW` | `DOUBLE` | 0.28% | Source attribute `G11_SKEW` (DOUBLE; publisher has not released a separate field definition). |
| `G12_CURVED_BRDG_CD` | `VARCHAR` | 28.69% | Source attribute `G12_CURVED_BRDG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `G13_MAX_BRDG_HGHT` | `DOUBLE` | 28.69% | Maximum bridge height in **feet** (`99.0` = SNBI max-code cap). |
| `G14_SIDEHILL_BRDG_CD` | `VARCHAR` | 28.69% | Source attribute `G14_SIDEHILL_BRDG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `G15_IRREG_DECK_AREA` | `DOUBLE` | 97.21% | Source attribute `G15_IRREG_DECK_AREA` (DOUBLE; publisher has not released a separate field definition). |
| `G16_CALC_DECK_AREA` | `DOUBLE` | 0.28% | Source attribute `G16_CALC_DECK_AREA` (DOUBLE; publisher has not released a separate field definition). |
| `LR01_DESGN_LD_CD` | `VARCHAR` | 0.28% | Source attribute `LR01_DESGN_LD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `LR02_DESGN_MTHD_CD` | `VARCHAR` | 28.69% | Source attribute `LR02_DESGN_MTHD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `LR03_LD_RTNG_DT` | `TIMESTAMP WITH TIME ZONE` | 30.08% | Source attribute `LR03_LD_RTNG_DT` (DOUBLE; publisher has not released a separate field definition). |
| `LR04_LD_RTNG_MTHD_CD` | `VARCHAR` | 0.28% | Source attribute `LR04_LD_RTNG_MTHD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `LR05_INV_LD_RTNG_FCTR` | `DOUBLE` | 1.95% | Source attribute `LR05_INV_LD_RTNG_FCTR` (DOUBLE; publisher has not released a separate field definition). |
| `LR06_OPRTG_LD_RTNG_FCTR` | `DOUBLE` | 1.95% | Source attribute `LR06_OPRTG_LD_RTNG_FCTR` (DOUBLE; publisher has not released a separate field definition). |
| `LR07_CTRL_LEGL_LD_FCTR` | `DOUBLE` | 30.92% | Source attribute `LR07_CTRL_LEGL_LD_FCTR` (DOUBLE; publisher has not released a separate field definition). |
| `LR08_RTN_PRMT_LDS_CD` | `VARCHAR` | 2.23% | Source attribute `LR08_RTN_PRMT_LDS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `IR01_NTSM_INSP_RQRD_CD` | `VARCHAR` | 2.23% | Source attribute `IR01_NTSM_INSP_RQRD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `IR02_FATIGUE_DTLS_CD` | `VARCHAR` | 98.89% | Source attribute `IR02_FATIGUE_DTLS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `IR03_UW_INSP_RQRD_CD` | `VARCHAR` | 2.23% | Source attribute `IR03_UW_INSP_RQRD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `IR04_CMPLX_FEAT_CD` | `VARCHAR` | 0.0% | Source attribute `IR04_CMPLX_FEAT_CD` (VARCHAR; publisher has not released a separate field definition). |
| `IE02_INSP_BEGIN_DT_INIT` | `TIMESTAMP WITH TIME ZONE` | 99.72% | Source attribute `IE02_INSP_BEGIN_DT_INIT` (DOUBLE; publisher has not released a separate field definition). |
| `IE03_INSP_CMPLT_DT_INIT` | `TIMESTAMP WITH TIME ZONE` | 99.72% | Source attribute `IE03_INSP_CMPLT_DT_INIT` (DOUBLE; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_INIT` | `DOUBLE` | 98.89% | Source attribute `IE05_INSP_INTVL_INIT` (DOUBLE; publisher has not released a separate field definition). |
| `IE06_INSP_DUE_DT_INIT` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `IE06_INSP_DUE_DT_INIT` (DOUBLE; publisher has not released a separate field definition). |
| `IE02_INSP_BEGIN_DT_RTN` | `TIMESTAMP WITH TIME ZONE` | 0.28% | Source attribute `IE02_INSP_BEGIN_DT_RTN` (BIGINT; publisher has not released a separate field definition). |
| `IE03_INSP_CMPLT_DT_RTN` | `TIMESTAMP WITH TIME ZONE` | 0.28% | Source attribute `IE03_INSP_CMPLT_DT_RTN` (BIGINT; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_RTN` | `INTEGER` | 0.0% | Source attribute `IE05_INSP_INTVL_RTN` (INTEGER; publisher has not released a separate field definition). |
| `IE06_INSP_DUE_DT_RTN` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `IE06_INSP_DUE_DT_RTN` (BIGINT; publisher has not released a separate field definition). |
| `IE02_INSP_BEGIN_DT_UW` | `TIMESTAMP WITH TIME ZONE` | 92.76% | Source attribute `IE02_INSP_BEGIN_DT_UW` (DOUBLE; publisher has not released a separate field definition). |
| `IE03_INSP_CMPLT_DT_UW` | `TIMESTAMP WITH TIME ZONE` | 92.76% | Source attribute `IE03_INSP_CMPLT_DT_UW` (DOUBLE; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_UW` | `DOUBLE` | 92.76% | Source attribute `IE05_INSP_INTVL_UW` (DOUBLE; publisher has not released a separate field definition). |
| `IE06_INSP_DUE_DT_UW` | `TIMESTAMP WITH TIME ZONE` | 95.26% | Source attribute `IE06_INSP_DUE_DT_UW` (DOUBLE; publisher has not released a separate field definition). |
| `IE02_INSP_BEGIN_DT_NSTM` | `TIMESTAMP WITH TIME ZONE` | 99.16% | Source attribute `IE02_INSP_BEGIN_DT_NSTM` (DOUBLE; publisher has not released a separate field definition). |
| `IE03_INSP_CMPLT_DT_NSTM` | `TIMESTAMP WITH TIME ZONE` | 99.16% | Source attribute `IE03_INSP_CMPLT_DT_NSTM` (DOUBLE; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_NSTM` | `DOUBLE` | 99.16% | Source attribute `IE05_INSP_INTVL_NSTM` (DOUBLE; publisher has not released a separate field definition). |
| `IE06_INSP_DUE_DT_NSTM` | `TIMESTAMP WITH TIME ZONE` | 99.16% | Source attribute `IE06_INSP_DUE_DT_NSTM` (DOUBLE; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_SVC` | `DOUBLE` | 100.0% | Source attribute `IE05_INSP_INTVL_SVC` (INTEGER; publisher has not released a separate field definition). |
| `IE05_INSP_INTVL_SCOUR_MNTR` | `DOUBLE` | 100.0% | Source attribute `IE05_INSP_INTVL_SCOUR_MNTR` (INTEGER; publisher has not released a separate field definition). |
| `C01_DECK_COND_RTNG_CD` | `VARCHAR` | 0.0% | Source attribute `C01_DECK_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C02_SUPRSTRUC_COND_RTNG_CD` | `VARCHAR` | 0.0% | Source attribute `C02_SUPRSTRUC_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C03_SUBSTRUC_COND_RTNG_CD` | `VARCHAR` | 0.0% | Source attribute `C03_SUBSTRUC_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C04_CULV_COND_RTNG_CD` | `VARCHAR` | 0.0% | Source attribute `C04_CULV_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C05_RLG_COND_RTNG_CD` | `VARCHAR` | 28.69% | Source attribute `C05_RLG_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C06_RLG_TRANS_COND_RTNG_CD` | `VARCHAR` | 12.81% | Source attribute `C06_RLG_TRANS_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C07_BEARING_COND_RTNG_CD` | `VARCHAR` | 28.69% | Source attribute `C07_BEARING_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C08_JOINT_COND_RTNG_CD` | `VARCHAR` | 28.69% | Source attribute `C08_JOINT_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C09_CHNL_COND_RTNG_CD` | `VARCHAR` | 0.28% | Source attribute `C09_CHNL_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C10_CHNL_PROT_COND_RTNG_CD` | `VARCHAR` | 28.69% | Source attribute `C10_CHNL_PROT_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C11_SCOUR_COND_RTNG_CD` | `VARCHAR` | 0.28% | Source attribute `C11_SCOUR_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C12_BRDG_COND_CLASS_CD` | `VARCHAR` | 0.0% | Source attribute `C12_BRDG_COND_CLASS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C13_LWST_COND_RTNG_CD` | `VARCHAR` | 47.63% | Source attribute `C13_LWST_COND_RTNG_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C14_NSTM_INSP_COND_CD` | `VARCHAR` | 75.49% | Source attribute `C14_NSTM_INSP_COND_CD` (VARCHAR; publisher has not released a separate field definition). |
| `C15_UW_INSP_COND_CD` | `VARCHAR` | 77.99% | Source attribute `C15_UW_INSP_COND_CD` (VARCHAR; publisher has not released a separate field definition). |
| `RDWY_APRCH_COND_RTNG` | `VARCHAR` | 0.0% | Source attribute `RDWY_APRCH_COND_RTNG` (VARCHAR; publisher has not released a separate field definition). |
| `F011_FEAT_TYP_SLCTN_CD` | `VARCHAR` | 2.23% | Source attribute `F011_FEAT_TYP_SLCTN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `F01_FEAT_TYP` | `VARCHAR` | 2.23% | Source attribute `F01_FEAT_TYP` (VARCHAR; publisher has not released a separate field definition). |
| `F02_FEAT_LOC_CD` | `VARCHAR` | 2.23% | Source attribute `F02_FEAT_LOC_CD` (VARCHAR; publisher has not released a separate field definition). |
| `F03_FEAT_NM` | `VARCHAR` | 2.23% | Source attribute `F03_FEAT_NM` (VARCHAR; publisher has not released a separate field definition). |
| `H01_FUNCL_CLASS_CD` | `VARCHAR` | 2.23% | Source attribute `H01_FUNCL_CLASS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `H02_URB_CD` | `VARCHAR` | 2.23% | Source attribute `H02_URB_CD` (VARCHAR; publisher has not released a separate field definition). |
| `H03_NHS_DSGNAT_CD` | `VARCHAR` | 2.23% | Source attribute `H03_NHS_DSGNAT_CD` (VARCHAR; publisher has not released a separate field definition). |
| `H04_NATL_HWY_FRGHT_NTWK_CD` | `VARCHAR` | 2.23% | Source attribute `H04_NATL_HWY_FRGHT_NTWK_CD` (VARCHAR; publisher has not released a separate field definition). |
| `H05_STRAHNET_DSGNAT_CD` | `VARCHAR` | 2.23% | Source attribute `H05_STRAHNET_DSGNAT_CD` (VARCHAR; publisher has not released a separate field definition). |
| `H06_LRS_RTE_ID` | `VARCHAR` | 32.31% | Source attribute `H06_LRS_RTE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `H07_LRS_MILE_PNT` | `DOUBLE` | 2.23% | Source attribute `H07_LRS_MILE_PNT` (DOUBLE; publisher has not released a separate field definition). |
| `H08_LN_ON_HWY` | `DOUBLE` | 2.23% | Source attribute `H08_LN_ON_HWY` (DOUBLE; publisher has not released a separate field definition). |
| `H09_AADT` | `DOUBLE` | 2.23% | Source attribute `H09_AADT` (DOUBLE; publisher has not released a separate field definition). |
| `H10_AADTT` | `DOUBLE` | 2.23% | Source attribute `H10_AADTT` (DOUBLE; publisher has not released a separate field definition). |
| `H11_YR_OF_AADT` | `DOUBLE` | 2.23% | Source attribute `H11_YR_OF_AADT` (DOUBLE; publisher has not released a separate field definition). |
| `H12_HWY_MAX_USBL_VERT_CLRNC` | `DOUBLE` | 2.23% | Source attribute `H12_HWY_MAX_USBL_VERT_CLRNC` (DOUBLE; publisher has not released a separate field definition). |
| `H13_HWY_MIN_VERT_CLRNC` | `DOUBLE` | 2.23% | Source attribute `H13_HWY_MIN_VERT_CLRNC` (DOUBLE; publisher has not released a separate field definition). |
| `H14_HWY_MIN_HRZNTL_CLRNC_LT` | `DOUBLE` | 3.06% | Source attribute `H14_HWY_MIN_HRZNTL_CLRNC_LT` (DOUBLE; publisher has not released a separate field definition). |
| `H15_HWY_MIN_HRZNTL_CLRNC_RT` | `DOUBLE` | 3.06% | Source attribute `H15_HWY_MIN_HRZNTL_CLRNC_RT` (DOUBLE; publisher has not released a separate field definition). |
| `H16_HWY_MAX_USBL_SRFC_WDTH` | `DOUBLE` | 2.23% | Source attribute `H16_HWY_MAX_USBL_SRFC_WDTH` (DOUBLE; publisher has not released a separate field definition). |
| `H17_BYPASS_DETOUR_LNGTH` | `DOUBLE` | 2.23% | Source attribute `H17_BYPASS_DETOUR_LNGTH` (DOUBLE; publisher has not released a separate field definition). |
| `H18_XING_BRDG_NBR` | `VARCHAR` | 99.72% | Source attribute `H18_XING_BRDG_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `MIN_VERT_CLRNC` | `DOUBLE` | 100.0% | Source attribute `MIN_VERT_CLRNC` (INTEGER; publisher has not released a separate field definition). |
| `HAS_NAVIGBL_WATRWY` | `DOUBLE` | 100.0% | Source attribute `HAS_NAVIGBL_WATRWY` (INTEGER; publisher has not released a separate field definition). |
| `AP01_APRCH_RDWAY_ALGN_CD` | `VARCHAR` | 0.28% | Source attribute `AP01_APRCH_RDWAY_ALGN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `AP02_OVRTOP_LIKELIHOOD_CD` | `VARCHAR` | 34.82% | Source attribute `AP02_OVRTOP_LIKELIHOOD_CD` (VARCHAR; publisher has not released a separate field definition). |
| `AP03_SCOUR_VULN_CD` | `VARCHAR` | 35.1% | Source attribute `AP03_SCOUR_VULN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `AP04_SCOUR_PLAN_ACTN_CD` | `VARCHAR` | 34.82% | Source attribute `AP04_SCOUR_PLAN_ACTN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `AP05_SEISMIC_VULN_CD` | `VARCHAR` | 32.31% | Source attribute `AP05_SEISMIC_VULN_CD` (VARCHAR; publisher has not released a separate field definition). |
| `W01_YR_BLT` | `DOUBLE` | 0.28% | Source attribute `W01_YR_BLT` (DOUBLE; publisher has not released a separate field definition). |
| `L05_LAT_DD` | `VARCHAR` | 0.0% | Source attribute `L05_LAT_DD` (VARCHAR; publisher has not released a separate field definition). |
| `L06_LONG_DD` | `VARCHAR` | 0.0% | Source attribute `L06_LONG_DD` (VARCHAR; publisher has not released a separate field definition). |
| `GOOGLE_MAPS` | `VARCHAR` | 0.0% | Source attribute `GOOGLE_MAPS` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- All 14 raw ArcGIS Unix epoch-millisecond date columns (`PS02_POST_STAT_CHNG_DT`, `LR03_LD_RTNG_DT`, and `IE02`/`IE03`/`IE06_INSP_*_DT_{INIT,RTN,UW,NSTM}`) were converted to UTC `TIMESTAMP WITH TIME ZONE` with upstream sentinel dates (`1900-01-01` and `1969-12-31`) nulled; 6 unpopulated integer-typed date columns (`*_SVC`, `*_SCOUR_MNTR`) were dropped.
- **Units & cap codes:** FHWA SNBI bridge geometry dimensions (`G02_TOT_BRDG_LNGTH`, `G05_BRDG_WDTH_OUT_OUT`, `G06_BRDG_WDTH_CURB_CURB`, `G13_MAX_BRDG_HGHT`) are in **feet**. Upstream values `G05_BRDG_WDTH_OUT_OUT = 999.0` (1 culvert) and `G13_MAX_BRDG_HGHT = 99.0` (4 international border bridges) represent SNBI maximum field-width cap codes.

## License & Provenance

- **Producer:** Texas Department of Transportation (TxDOT)
- **Upstream source:** [https://gis-txdot.opendata.arcgis.com/](https://gis-txdot.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://www.txdot.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
