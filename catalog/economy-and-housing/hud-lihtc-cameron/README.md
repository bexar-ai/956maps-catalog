# HUD Low-Income Housing Tax Credit (LIHTC) Properties (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-lihtc-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

US Department of Housing and Urban Development (HUD) Low-Income Housing Tax Credit (LIHTC) affordable housing properties in Cameron County, Texas, including total units, low-income units, bedroom mix, placed-in-service year, and credit allocation metadata.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-lihtc-cameron/hud-lihtc-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `HUD_ID` | `VARCHAR` | 0.0% | Source attribute `HUD_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PROJECT` | `VARCHAR` | 0.0% | Source attribute `PROJECT` (VARCHAR; publisher has not released a separate field definition). |
| `PROJ_ADD` | `VARCHAR` | 0.0% | Source attribute `PROJ_ADD` (VARCHAR; publisher has not released a separate field definition). |
| `PROJ_CTY` | `VARCHAR` | 0.0% | Source attribute `PROJ_CTY` (VARCHAR; publisher has not released a separate field definition). |
| `PROJ_ST` | `VARCHAR` | 0.0% | Source attribute `PROJ_ST` (VARCHAR; publisher has not released a separate field definition). |
| `PROJ_ZIP` | `VARCHAR` | 9.8% | Source attribute `PROJ_ZIP` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_ID` | `VARCHAR` | 0.0% | Source attribute `STATE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `CONTACT` | `INTEGER` | 100.0% | Source attribute `CONTACT` (INTEGER; publisher has not released a separate field definition). |
| `COMPANY` | `INTEGER` | 100.0% | Source attribute `COMPANY` (INTEGER; publisher has not released a separate field definition). |
| `CO_ADD` | `INTEGER` | 100.0% | Source attribute `CO_ADD` (INTEGER; publisher has not released a separate field definition). |
| `CO_CTY` | `INTEGER` | 100.0% | Source attribute `CO_CTY` (INTEGER; publisher has not released a separate field definition). |
| `CO_ST` | `INTEGER` | 100.0% | Source attribute `CO_ST` (INTEGER; publisher has not released a separate field definition). |
| `CO_ZIP` | `INTEGER` | 100.0% | Source attribute `CO_ZIP` (INTEGER; publisher has not released a separate field definition). |
| `CO_TEL` | `INTEGER` | 100.0% | Source attribute `CO_TEL` (INTEGER; publisher has not released a separate field definition). |
| `ALLOCAMT` | `DOUBLE` | 90.2% | Source attribute `ALLOCAMT` (DOUBLE; publisher has not released a separate field definition). |
| `N_UNITS` | `INTEGER` | 0.0% | Source attribute `N_UNITS` (INTEGER; publisher has not released a separate field definition). |
| `LI_UNITS` | `DOUBLE` | 19.61% | Source attribute `LI_UNITS` (DOUBLE; publisher has not released a separate field definition). |
| `N_0BR` | `DOUBLE` | 41.18% | Source attribute `N_0BR` (DOUBLE; publisher has not released a separate field definition). |
| `N_1BR` | `DOUBLE` | 41.18% | Source attribute `N_1BR` (DOUBLE; publisher has not released a separate field definition). |
| `N_2BR` | `DOUBLE` | 41.18% | Source attribute `N_2BR` (DOUBLE; publisher has not released a separate field definition). |
| `N_3BR` | `DOUBLE` | 41.18% | Source attribute `N_3BR` (DOUBLE; publisher has not released a separate field definition). |
| `N_4BR` | `DOUBLE` | 41.18% | Source attribute `N_4BR` (DOUBLE; publisher has not released a separate field definition). |
| `INC_CEIL` | `VARCHAR` | 35.29% | Source attribute `INC_CEIL` (VARCHAR; publisher has not released a separate field definition). |
| `LOW_CEIL` | `VARCHAR` | 58.82% | Source attribute `LOW_CEIL` (VARCHAR; publisher has not released a separate field definition). |
| `CEILUNIT` | `DOUBLE` | 66.67% | Source attribute `CEILUNIT` (DOUBLE; publisher has not released a separate field definition). |
| `YR_PIS` | `VARCHAR` | 0.0% | Source attribute `YR_PIS` (VARCHAR; publisher has not released a separate field definition). |
| `YR_ALLOC` | `VARCHAR` | 0.0% | Source attribute `YR_ALLOC` (VARCHAR; publisher has not released a separate field definition). |
| `NON_PROF` | `VARCHAR` | 25.49% | Source attribute `NON_PROF` (VARCHAR; publisher has not released a separate field definition). |
| `BASIS` | `VARCHAR` | 13.73% | Source attribute `BASIS` (VARCHAR; publisher has not released a separate field definition). |
| `BOND` | `VARCHAR` | 47.06% | Source attribute `BOND` (VARCHAR; publisher has not released a separate field definition). |
| `MFF_RA` | `VARCHAR` | 90.2% | Source attribute `MFF_RA` (VARCHAR; publisher has not released a separate field definition). |
| `FMHA_514` | `VARCHAR` | 62.75% | Source attribute `FMHA_514` (VARCHAR; publisher has not released a separate field definition). |
| `FMHA_515` | `VARCHAR` | 37.25% | Source attribute `FMHA_515` (VARCHAR; publisher has not released a separate field definition). |
| `FMHA_538` | `VARCHAR` | 84.31% | Source attribute `FMHA_538` (VARCHAR; publisher has not released a separate field definition). |
| `HOME` | `VARCHAR` | 29.41% | Source attribute `HOME` (VARCHAR; publisher has not released a separate field definition). |
| `HOME_AMT` | `DOUBLE` | 29.41% | Source attribute `HOME_AMT` (DOUBLE; publisher has not released a separate field definition). |
| `TCAP` | `VARCHAR` | 68.63% | Source attribute `TCAP` (VARCHAR; publisher has not released a separate field definition). |
| `TCAP_AMT` | `DOUBLE` | 68.63% | Source attribute `TCAP_AMT` (DOUBLE; publisher has not released a separate field definition). |
| `CDBG` | `VARCHAR` | 43.14% | Source attribute `CDBG` (VARCHAR; publisher has not released a separate field definition). |
| `CDBG_AMT` | `DOUBLE` | 43.14% | Source attribute `CDBG_AMT` (DOUBLE; publisher has not released a separate field definition). |
| `FHA` | `VARCHAR` | 84.31% | Source attribute `FHA` (VARCHAR; publisher has not released a separate field definition). |
| `HOPEVI` | `VARCHAR` | 90.2% | Source attribute `HOPEVI` (VARCHAR; publisher has not released a separate field definition). |
| `HPVI_AMT` | `DOUBLE` | 62.75% | Source attribute `HPVI_AMT` (DOUBLE; publisher has not released a separate field definition). |
| `TCEP` | `VARCHAR` | 62.75% | Source attribute `TCEP` (VARCHAR; publisher has not released a separate field definition). |
| `TCEP_AMT` | `DOUBLE` | 62.75% | Source attribute `TCEP_AMT` (DOUBLE; publisher has not released a separate field definition). |
| `RENTASSIST` | `VARCHAR` | 86.27% | Source attribute `RENTASSIST` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_POP` | `VARCHAR` | 29.41% | Source attribute `TRGT_POP` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_FAM` | `VARCHAR` | 56.86% | Source attribute `TRGT_FAM` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_ELD` | `VARCHAR` | 56.86% | Source attribute `TRGT_ELD` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_DIS` | `VARCHAR` | 56.86% | Source attribute `TRGT_DIS` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_HML` | `VARCHAR` | 56.86% | Source attribute `TRGT_HML` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_OTHER` | `VARCHAR` | 56.86% | Source attribute `TRGT_OTHER` (VARCHAR; publisher has not released a separate field definition). |
| `TRGT_SPC` | `VARCHAR` | 90.2% | Source attribute `TRGT_SPC` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE` | `VARCHAR` | 33.33% | Source attribute `TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `CREDIT` | `VARCHAR` | 39.22% | Source attribute `CREDIT` (VARCHAR; publisher has not released a separate field definition). |
| `N_UNITSR` | `INTEGER` | 0.0% | Source attribute `N_UNITSR` (INTEGER; publisher has not released a separate field definition). |
| `LI_UNITR` | `INTEGER` | 0.0% | Source attribute `LI_UNITR` (INTEGER; publisher has not released a separate field definition). |
| `DDA` | `VARCHAR` | 76.47% | Source attribute `DDA` (VARCHAR; publisher has not released a separate field definition). |
| `QCT` | `VARCHAR` | 41.18% | Source attribute `QCT` (VARCHAR; publisher has not released a separate field definition). |
| `NONPROG` | `INTEGER` | 100.0% | Source attribute `NONPROG` (INTEGER; publisher has not released a separate field definition). |
| `DATANOTE` | `VARCHAR` | 78.43% | Source attribute `DATANOTE` (VARCHAR; publisher has not released a separate field definition). |
| `METRO_TRACT` | `VARCHAR` | 19.61% | Source attribute `METRO_TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `STATE2KX` | `VARCHAR` | 0.0% | Source attribute `STATE2KX` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_NM2KX` | `VARCHAR` | 0.0% | Source attribute `CNTY_NM2KX` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY2KX` | `VARCHAR` | 0.0% | Source attribute `CNTY2KX` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT2KX` | `VARCHAR` | 0.0% | Source attribute `TRACT2KX` (VARCHAR; publisher has not released a separate field definition). |
| `BG2KX` | `VARCHAR` | 15.69% | Source attribute `BG2KX` (VARCHAR; publisher has not released a separate field definition). |
| `BLOCK2KX` | `VARCHAR` | 17.65% | Source attribute `BLOCK2KX` (VARCHAR; publisher has not released a separate field definition). |
| `CURCNTY_NM` | `VARCHAR` | 0.0% | Source attribute `CURCNTY_NM` (VARCHAR; publisher has not released a separate field definition). |
| `CURCNTY` | `VARCHAR` | 0.0% | Source attribute `CURCNTY` (VARCHAR; publisher has not released a separate field definition). |
| `CURCOSUB` | `VARCHAR` | 0.0% | Source attribute `CURCOSUB` (VARCHAR; publisher has not released a separate field definition). |
| `CURCOSUB_NM` | `VARCHAR` | 0.0% | Source attribute `CURCOSUB_NM` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE2KX` | `VARCHAR` | 0.0% | Source attribute `PLACE2KX` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE_NM2KX` | `VARCHAR` | 0.0% | Source attribute `PLACE_NM2KX` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE_CC2KX` | `VARCHAR` | 0.0% | Source attribute `PLACE_CC2KX` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE_INC2KX` | `INTEGER` | 100.0% | Source attribute `PLACE_INC2KX` (INTEGER; publisher has not released a separate field definition). |
| `MSA` | `VARCHAR` | 0.0% | Source attribute `MSA` (VARCHAR; publisher has not released a separate field definition). |
| `MSA_NM` | `VARCHAR` | 17.65% | Source attribute `MSA_NM` (VARCHAR; publisher has not released a separate field definition). |
| `METRO` | `VARCHAR` | 0.0% | Source attribute `METRO` (VARCHAR; publisher has not released a separate field definition). |
| `MICRO` | `VARCHAR` | 0.0% | Source attribute `MICRO` (VARCHAR; publisher has not released a separate field definition). |
| `FCD_FIPS91` | `VARCHAR` | 0.0% | Source attribute `FCD_FIPS91` (VARCHAR; publisher has not released a separate field definition). |
| `HLC` | `VARCHAR` | 5.88% | Source attribute `HLC` (VARCHAR; publisher has not released a separate field definition). |
| `DPV` | `VARCHAR` | 17.65% | Source attribute `DPV` (VARCHAR; publisher has not released a separate field definition). |
| `DPVRC` | `INTEGER` | 100.0% | Source attribute `DPVRC` (INTEGER; publisher has not released a separate field definition). |
| `STD_ADDR` | `VARCHAR` | 17.65% | Source attribute `STD_ADDR` (VARCHAR; publisher has not released a separate field definition). |
| `URB_OUT` | `INTEGER` | 100.0% | Source attribute `URB_OUT` (INTEGER; publisher has not released a separate field definition). |
| `STD_CITY` | `VARCHAR` | 0.0% | Source attribute `STD_CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STD_ST` | `VARCHAR` | 0.0% | Source attribute `STD_ST` (VARCHAR; publisher has not released a separate field definition). |
| `STD_ZIP5` | `VARCHAR` | 0.0% | Source attribute `STD_ZIP5` (VARCHAR; publisher has not released a separate field definition). |
| `STD_ZIP9` | `VARCHAR` | 17.65% | Source attribute `STD_ZIP9` (VARCHAR; publisher has not released a separate field definition). |
| `ZIP_CLASS` | `INTEGER` | 100.0% | Source attribute `ZIP_CLASS` (INTEGER; publisher has not released a separate field definition). |
| `ZCTA2KX` | `VARCHAR` | 0.0% | Source attribute `ZCTA2KX` (VARCHAR; publisher has not released a separate field definition). |
| `DPBC` | `VARCHAR` | 17.65% | Source attribute `DPBC` (VARCHAR; publisher has not released a separate field definition). |
| `DPBC_CKSUM` | `VARCHAR` | 17.65% | Source attribute `DPBC_CKSUM` (VARCHAR; publisher has not released a separate field definition). |
| `STD_ZIP11` | `VARCHAR` | 17.65% | Source attribute `STD_ZIP11` (VARCHAR; publisher has not released a separate field definition). |
| `ADDR_TYPE` | `VARCHAR` | 17.65% | Source attribute `ADDR_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `APT_NO` | `VARCHAR` | 90.2% | Source attribute `APT_NO` (VARCHAR; publisher has not released a separate field definition). |
| `APT_TYPE` | `VARCHAR` | 90.2% | Source attribute `APT_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `C1PGRC` | `VARCHAR` | 82.35% | Source attribute `C1PGRC` (VARCHAR; publisher has not released a separate field definition). |
| `C1PPRB` | `VARCHAR` | 17.65% | Source attribute `C1PPRB` (VARCHAR; publisher has not released a separate field definition). |
| `C1PDRC` | `VARCHAR` | 98.04% | Source attribute `C1PDRC` (VARCHAR; publisher has not released a separate field definition). |
| `C1PSRC` | `VARCHAR` | 98.04% | Source attribute `C1PSRC` (VARCHAR; publisher has not released a separate field definition). |
| `C1PARC` | `VARCHAR` | 27.45% | Source attribute `C1PARC` (VARCHAR; publisher has not released a separate field definition). |
| `C1PRC9` | `VARCHAR` | 82.35% | Source attribute `C1PRC9` (VARCHAR; publisher has not released a separate field definition). |
| `MSGUSPS` | `VARCHAR` | 0.0% | Source attribute `MSGUSPS` (VARCHAR; publisher has not released a separate field definition). |
| `LAT` | `DOUBLE` | 0.0% | Source attribute `LAT` (DOUBLE; publisher has not released a separate field definition). |
| `LON` | `DOUBLE` | 0.0% | Source attribute `LON` (DOUBLE; publisher has not released a separate field definition). |
| `RC2KX` | `VARCHAR` | 0.0% | Source attribute `RC2KX` (VARCHAR; publisher has not released a separate field definition). |
| `STM2KX` | `VARCHAR` | 82.35% | Source attribute `STM2KX` (VARCHAR; publisher has not released a separate field definition). |
| `LVL2KX` | `VARCHAR` | 0.0% | Source attribute `LVL2KX` (VARCHAR; publisher has not released a separate field definition). |
| `UR` | `VARCHAR` | 0.0% | Source attribute `UR` (VARCHAR; publisher has not released a separate field definition). |
| `MSG2KX` | `VARCHAR` | 0.0% | Source attribute `MSG2KX` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA` | `VARCHAR` | 0.0% | Source attribute `CBSA` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_NM` | `VARCHAR` | 0.0% | Source attribute `CBSA_NM` (VARCHAR; publisher has not released a separate field definition). |
| `NECTA` | `VARCHAR` | 0.0% | Source attribute `NECTA` (VARCHAR; publisher has not released a separate field definition). |
| `NECTA_NM` | `INTEGER` | 100.0% | Source attribute `NECTA_NM` (INTEGER; publisher has not released a separate field definition). |
| `COUNTY_LEVEL` | `VARCHAR` | 0.0% | Source attribute `COUNTY_LEVEL` (VARCHAR; publisher has not released a separate field definition). |
| `PLACE_LEVEL` | `VARCHAR` | 0.0% | Source attribute `PLACE_LEVEL` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT_LEVEL` | `VARCHAR` | 0.0% | Source attribute `TRACT_LEVEL` (VARCHAR; publisher has not released a separate field definition). |
| `BLKGRP_LEVEL` | `VARCHAR` | 15.69% | Source attribute `BLKGRP_LEVEL` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** US Department of Housing and Urban Development (HUD)
- **Upstream source:** [https://www.huduser.gov/portal/datasets/lihtc.html](https://www.huduser.gov/portal/datasets/lihtc.html)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
