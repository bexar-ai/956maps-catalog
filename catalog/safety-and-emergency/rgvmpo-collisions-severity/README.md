# RGVMPO Traffic Collisions by Severity

**[Open in data browser](https://956maps.com/#/safety-and-emergency/rgvmpo-collisions-severity/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

26,609 regional traffic collision records with 141 TxDOT CRIS attributes (7,043 in Cameron County).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/rgvmpo-collisions-severity/rgvmpo-collisions-severity.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Crash_ID` | `BIGINT` | 0.0% | Source attribute `Crash_ID` (BIGINT; publisher has not released a separate field definition). |
| `F_1000_Dam` | `VARCHAR` | 0.0% | Source attribute `F_1000_Dam` (VARCHAR; publisher has not released a separate field definition). |
| `Active_Sch` | `VARCHAR` | 0.0% | Source attribute `Active_Sch` (VARCHAR; publisher has not released a separate field definition). |
| `Adjusted_A` | `VARCHAR` | 92.34% | Source attribute `Adjusted_A` (VARCHAR; publisher has not released a separate field definition). |
| `Adjusted_P` | `VARCHAR` | 92.34% | Source attribute `Adjusted_P` (VARCHAR; publisher has not released a separate field definition). |
| `Adjusted_R` | `VARCHAR` | 0.0% | Source attribute `Adjusted_R` (VARCHAR; publisher has not released a separate field definition). |
| `Agency` | `VARCHAR` | 0.0% | Source attribute `Agency` (VARCHAR; publisher has not released a separate field definition). |
| `At_Interse` | `VARCHAR` | 0.0% | Source attribute `At_Interse` (VARCHAR; publisher has not released a separate field definition). |
| `Average_Da` | `VARCHAR` | 92.34% | Source attribute `Average_Da` (VARCHAR; publisher has not released a separate field definition). |
| `Average__1` | `VARCHAR` | 92.34% | Source attribute `Average__1` (VARCHAR; publisher has not released a separate field definition). |
| `Bridge_Det` | `VARCHAR` | 0.0% | Source attribute `Bridge_Det` (VARCHAR; publisher has not released a separate field definition). |
| `Case_ID` | `VARCHAR` | 0.0% | Source attribute `Case_ID` (VARCHAR; publisher has not released a separate field definition). |
| `City` | `VARCHAR` | 0.0% | Source attribute `City` (VARCHAR; publisher has not released a separate field definition). |
| `Commercial` | `VARCHAR` | 0.0% | Source attribute `Commercial` (VARCHAR; publisher has not released a separate field definition). |
| `Constructi` | `VARCHAR` | 0.0% | Source attribute `Constructi` (VARCHAR; publisher has not released a separate field definition). |
| `Construc_1` | `VARCHAR` | 0.0% | Source attribute `Construc_1` (VARCHAR; publisher has not released a separate field definition). |
| `Contributi` | `VARCHAR` | 0.0% | Source attribute `Contributi` (VARCHAR; publisher has not released a separate field definition). |
| `Primary_Co` | `VARCHAR` | 0.0% | Source attribute `Primary_Co` (VARCHAR; publisher has not released a separate field definition). |
| `PCF_Catego` | `VARCHAR` | 0.0% | Source attribute `PCF_Catego` (VARCHAR; publisher has not released a separate field definition). |
| `Control_Se` | `BIGINT` | 0.0% | Source attribute `Control_Se` (BIGINT; publisher has not released a separate field definition). |
| `Control__1` | `DOUBLE` | 0.0% | Source attribute `Control__1` (DOUBLE; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `Crash_Date` | `VARCHAR` | 60.75% | Source attribute `Crash_Date` (VARCHAR; publisher has not released a separate field definition). |
| `Crash_Deat` | `BIGINT` | 0.0% | Source attribute `Crash_Deat` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Mont` | `BIGINT` | 0.0% | Source attribute `Crash_Mont` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Non_` | `BIGINT` | 0.0% | Source attribute `Crash_Non_` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Not_` | `BIGINT` | 0.0% | Source attribute `Crash_Not_` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Numb` | `BIGINT` | 0.0% | Source attribute `Crash_Numb` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Poss` | `BIGINT` | 0.0% | Source attribute `Crash_Poss` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Seve` | `VARCHAR` | 0.0% | Source attribute `Crash_Seve` (VARCHAR; publisher has not released a separate field definition). |
| `Crash_Susp` | `BIGINT` | 0.0% | Source attribute `Crash_Susp` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Time` | `BIGINT` | 0.0% | Source attribute `Crash_Time` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Tota` | `BIGINT` | 0.0% | Source attribute `Crash_Tota` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Unkn` | `BIGINT` | 0.0% | Source attribute `Crash_Unkn` (BIGINT; publisher has not released a separate field definition). |
| `Crash_Year` | `BIGINT` | 0.0% | Source attribute `Crash_Year` (BIGINT; publisher has not released a separate field definition). |
| `Crossing_N` | `VARCHAR` | 99.87% | Source attribute `Crossing_N` (VARCHAR; publisher has not released a separate field definition). |
| `Culvert_Ty` | `VARCHAR` | 100.0% | Source attribute `Culvert_Ty` (VARCHAR; publisher has not released a separate field definition). |
| `Date_Arriv` | `VARCHAR` | 4.98% | Source attribute `Date_Arriv` (VARCHAR; publisher has not released a separate field definition). |
| `Date_Notif` | `VARCHAR` | 4.98% | Source attribute `Date_Notif` (VARCHAR; publisher has not released a separate field definition). |
| `Date_Roadw` | `VARCHAR` | 4.98% | Source attribute `Date_Roadw` (VARCHAR; publisher has not released a separate field definition). |
| `Date_Scene` | `VARCHAR` | 4.98% | Source attribute `Date_Scene` (VARCHAR; publisher has not released a separate field definition). |
| `Day_of_Wee` | `VARCHAR` | 0.0% | Source attribute `Day_of_Wee` (VARCHAR; publisher has not released a separate field definition). |
| `DFO` | `DOUBLE` | 0.0% | Source attribute `DFO` (DOUBLE; publisher has not released a separate field definition). |
| `Direction_` | `VARCHAR` | 100.0% | Source attribute `Direction_` (VARCHAR; publisher has not released a separate field definition). |
| `Feature_Cr` | `VARCHAR` | 100.0% | Source attribute `Feature_Cr` (VARCHAR; publisher has not released a separate field definition). |
| `First_Harm` | `VARCHAR` | 0.0% | Source attribute `First_Harm` (VARCHAR; publisher has not released a separate field definition). |
| `MVIW` | `VARCHAR` | 0.0% | Source attribute `MVIW` (VARCHAR; publisher has not released a separate field definition). |
| `Highway_Al` | `VARCHAR` | 100.0% | Source attribute `Highway_Al` (VARCHAR; publisher has not released a separate field definition). |
| `Highway_La` | `VARCHAR` | 92.34% | Source attribute `Highway_La` (VARCHAR; publisher has not released a separate field definition). |
| `Highway__1` | `VARCHAR` | 100.0% | Source attribute `Highway__1` (VARCHAR; publisher has not released a separate field definition). |
| `Highway_Nu` | `VARCHAR` | 92.32% | Source attribute `Highway_Nu` (VARCHAR; publisher has not released a separate field definition). |
| `Highway_Sy` | `VARCHAR` | 92.32% | Source attribute `Highway_Sy` (VARCHAR; publisher has not released a separate field definition). |
| `Hour_of_Da` | `VARCHAR` | 0.0% | Source attribute `Hour_of_Da` (VARCHAR; publisher has not released a separate field definition). |
| `Inside_Sho` | `VARCHAR` | 92.34% | Source attribute `Inside_Sho` (VARCHAR; publisher has not released a separate field definition). |
| `Intersecti` | `VARCHAR` | 98.26% | Source attribute `Intersecti` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_1` | `VARCHAR` | 98.26% | Source attribute `Intersec_1` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_2` | `VARCHAR` | 98.26% | Source attribute `Intersec_2` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_3` | `VARCHAR` | 100.0% | Source attribute `Intersec_3` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_4` | `VARCHAR` | 100.0% | Source attribute `Intersec_4` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_5` | `VARCHAR` | 0.0% | Source attribute `Intersec_5` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_6` | `VARCHAR` | 100.0% | Source attribute `Intersec_6` (VARCHAR; publisher has not released a separate field definition). |
| `Intersec_7` | `VARCHAR` | 0.0% | Source attribute `Intersec_7` (VARCHAR; publisher has not released a separate field definition). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `Left_Curb_` | `VARCHAR` | 92.37% | Source attribute `Left_Curb_` (VARCHAR; publisher has not released a separate field definition). |
| `Left_Shoul` | `VARCHAR` | 92.34% | Source attribute `Left_Shoul` (VARCHAR; publisher has not released a separate field definition). |
| `Left_Sho_1` | `VARCHAR` | 92.34% | Source attribute `Left_Sho_1` (VARCHAR; publisher has not released a separate field definition). |
| `Left_Sho_2` | `VARCHAR` | 92.34% | Source attribute `Left_Sho_2` (VARCHAR; publisher has not released a separate field definition). |
| `Light_Cond` | `VARCHAR` | 0.0% | Source attribute `Light_Cond` (VARCHAR; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `Manner_of_` | `VARCHAR` | 0.0% | Source attribute `Manner_of_` (VARCHAR; publisher has not released a separate field definition). |
| `Type_of_Co` | `VARCHAR` | 0.0% | Source attribute `Type_of_Co` (VARCHAR; publisher has not released a separate field definition). |
| `Median_Typ` | `VARCHAR` | 92.34% | Source attribute `Median_Typ` (VARCHAR; publisher has not released a separate field definition). |
| `Median_Wid` | `VARCHAR` | 92.34% | Source attribute `Median_Wid` (VARCHAR; publisher has not released a separate field definition). |
| `Median_W_1` | `VARCHAR` | 92.34% | Source attribute `Median_W_1` (VARCHAR; publisher has not released a separate field definition). |
| `Medical_Ad` | `VARCHAR` | 0.0% | Source attribute `Medical_Ad` (VARCHAR; publisher has not released a separate field definition). |
| `MPO` | `VARCHAR` | 0.0% | Source attribute `MPO` (VARCHAR; publisher has not released a separate field definition). |
| `Number_of_` | `VARCHAR` | 0.0% | Source attribute `Number_of_` (VARCHAR; publisher has not released a separate field definition). |
| `Number_of1` | `VARCHAR` | 92.34% | Source attribute `Number_of1` (VARCHAR; publisher has not released a separate field definition). |
| `Number_o_1` | `VARCHAR` | 100.0% | Source attribute `Number_o_1` (VARCHAR; publisher has not released a separate field definition). |
| `Number_o_2` | `VARCHAR` | 100.0% | Source attribute `Number_o_2` (VARCHAR; publisher has not released a separate field definition). |
| `Object_Str` | `VARCHAR` | 0.0% | Source attribute `Object_Str` (VARCHAR; publisher has not released a separate field definition). |
| `On_Bridge_` | `VARCHAR` | 100.0% | Source attribute `On_Bridge_` (VARCHAR; publisher has not released a separate field definition). |
| `On_System_` | `VARCHAR` | 0.0% | Source attribute `On_System_` (VARCHAR; publisher has not released a separate field definition). |
| `Other_Fact` | `VARCHAR` | 0.0% | Source attribute `Other_Fact` (VARCHAR; publisher has not released a separate field definition). |
| `Outside_Sh` | `VARCHAR` | 92.34% | Source attribute `Outside_Sh` (VARCHAR; publisher has not released a separate field definition). |
| `Percentage` | `VARCHAR` | 92.34% | Source attribute `Percentage` (VARCHAR; publisher has not released a separate field definition). |
| `Percenta_1` | `VARCHAR` | 92.34% | Source attribute `Percenta_1` (VARCHAR; publisher has not released a separate field definition). |
| `Physical_F` | `VARCHAR` | 0.0% | Source attribute `Physical_F` (VARCHAR; publisher has not released a separate field definition). |
| `Physical_1` | `VARCHAR` | 0.01% | Source attribute `Physical_1` (VARCHAR; publisher has not released a separate field definition). |
| `Population` | `VARCHAR` | 0.0% | Source attribute `Population` (VARCHAR; publisher has not released a separate field definition). |
| `Position_C` | `VARCHAR` | 100.0% | Source attribute `Position_C` (VARCHAR; publisher has not released a separate field definition). |
| `Private_Dr` | `VARCHAR` | 0.0% | Source attribute `Private_Dr` (VARCHAR; publisher has not released a separate field definition). |
| `Property_D` | `VARCHAR` | 0.0% | Source attribute `Property_D` (VARCHAR; publisher has not released a separate field definition). |
| `Railroad_C` | `VARCHAR` | 100.0% | Source attribute `Railroad_C` (VARCHAR; publisher has not released a separate field definition). |
| `Railroad_F` | `VARCHAR` | 0.0% | Source attribute `Railroad_F` (VARCHAR; publisher has not released a separate field definition). |
| `Reference_` | `VARCHAR` | 92.4% | Source attribute `Reference_` (VARCHAR; publisher has not released a separate field definition). |
| `Reference1` | `VARCHAR` | 92.4% | Source attribute `Reference1` (VARCHAR; publisher has not released a separate field definition). |
| `Right_Curb` | `VARCHAR` | 92.39% | Source attribute `Right_Curb` (VARCHAR; publisher has not released a separate field definition). |
| `Right_of_W` | `VARCHAR` | 92.34% | Source attribute `Right_of_W` (VARCHAR; publisher has not released a separate field definition). |
| `Right_Shou` | `VARCHAR` | 92.34% | Source attribute `Right_Shou` (VARCHAR; publisher has not released a separate field definition). |
| `Right_Sh_1` | `VARCHAR` | 92.34% | Source attribute `Right_Sh_1` (VARCHAR; publisher has not released a separate field definition). |
| `Right_Sh_2` | `VARCHAR` | 92.34% | Source attribute `Right_Sh_2` (VARCHAR; publisher has not released a separate field definition). |
| `Road_Base_` | `VARCHAR` | 100.0% | Source attribute `Road_Base_` (VARCHAR; publisher has not released a separate field definition). |
| `Road_Class` | `VARCHAR` | 0.0% | Source attribute `Road_Class` (VARCHAR; publisher has not released a separate field definition). |
| `Roadbed_Wi` | `VARCHAR` | 92.34% | Source attribute `Roadbed_Wi` (VARCHAR; publisher has not released a separate field definition). |
| `Roadway_Al` | `VARCHAR` | 0.0% | Source attribute `Roadway_Al` (VARCHAR; publisher has not released a separate field definition). |
| `Roadway_Fu` | `VARCHAR` | 92.34% | Source attribute `Roadway_Fu` (VARCHAR; publisher has not released a separate field definition). |
| `Roadway_Pa` | `VARCHAR` | 0.0% | Source attribute `Roadway_Pa` (VARCHAR; publisher has not released a separate field definition). |
| `Roadway_Re` | `VARCHAR` | 0.0% | Source attribute `Roadway_Re` (VARCHAR; publisher has not released a separate field definition). |
| `Roadway_Ty` | `VARCHAR` | 92.34% | Source attribute `Roadway_Ty` (VARCHAR; publisher has not released a separate field definition). |
| `Rural_Flag` | `VARCHAR` | 0.0% | Source attribute `Rural_Flag` (VARCHAR; publisher has not released a separate field definition). |
| `Rural_Urba` | `VARCHAR` | 92.34% | Source attribute `Rural_Urba` (VARCHAR; publisher has not released a separate field definition). |
| `School_Bus` | `VARCHAR` | 0.0% | Source attribute `School_Bus` (VARCHAR; publisher has not released a separate field definition). |
| `Secondary_` | `VARCHAR` | 100.0% | Source attribute `Secondary_` (VARCHAR; publisher has not released a separate field definition). |
| `Speed_Limi` | `BIGINT` | 0.0% | Source attribute `Speed_Limi` (BIGINT; publisher has not released a separate field definition). |
| `Street_Nam` | `VARCHAR` | 0.0% | Source attribute `Street_Nam` (VARCHAR; publisher has not released a separate field definition). |
| `Street_Num` | `VARCHAR` | 16.26% | Source attribute `Street_Num` (VARCHAR; publisher has not released a separate field definition). |
| `Surface_Co` | `VARCHAR` | 0.0% | Source attribute `Surface_Co` (VARCHAR; publisher has not released a separate field definition). |
| `Surface_Ty` | `VARCHAR` | 100.0% | Source attribute `Surface_Ty` (VARCHAR; publisher has not released a separate field definition). |
| `Surface_Wi` | `VARCHAR` | 92.34% | Source attribute `Surface_Wi` (VARCHAR; publisher has not released a separate field definition). |
| `Time_Roadw` | `VARCHAR` | 91.71% | Source attribute `Time_Roadw` (VARCHAR; publisher has not released a separate field definition). |
| `Time_Scene` | `VARCHAR` | 91.71% | Source attribute `Time_Scene` (VARCHAR; publisher has not released a separate field definition). |
| `Toll_Road_` | `VARCHAR` | 0.0% | Source attribute `Toll_Road_` (VARCHAR; publisher has not released a separate field definition). |
| `Traffic_Co` | `VARCHAR` | 0.0% | Source attribute `Traffic_Co` (VARCHAR; publisher has not released a separate field definition). |
| `TxDOT_Repo` | `VARCHAR` | 0.0% | Source attribute `TxDOT_Repo` (VARCHAR; publisher has not released a separate field definition). |
| `Under_Brid` | `VARCHAR` | 100.0% | Source attribute `Under_Brid` (VARCHAR; publisher has not released a separate field definition). |
| `Warning_De` | `VARCHAR` | 100.0% | Source attribute `Warning_De` (VARCHAR; publisher has not released a separate field definition). |
| `Weather_Co` | `VARCHAR` | 0.0% | Source attribute `Weather_Co` (VARCHAR; publisher has not released a separate field definition). |
| `Bicycle_Co` | `VARCHAR` | 0.0% | Source attribute `Bicycle_Co` (VARCHAR; publisher has not released a separate field definition). |
| `Pedestrian` | `VARCHAR` | 0.0% | Source attribute `Pedestrian` (VARCHAR; publisher has not released a separate field definition). |
| `Bike_Ped_C` | `VARCHAR` | 0.0% | Source attribute `Bike_Ped_C` (VARCHAR; publisher has not released a separate field definition). |
| `HIN__LRSP_` | `VARCHAR` | 100.0% | Source attribute `HIN__LRSP_` (VARCHAR; publisher has not released a separate field definition). |
| `HIN_VISION` | `VARCHAR` | 93.64% | Source attribute `HIN_VISION` (VARCHAR; publisher has not released a separate field definition). |
| `ISD` | `VARCHAR` | 100.0% | Source attribute `ISD` (VARCHAR; publisher has not released a separate field definition). |
| `School` | `VARCHAR` | 100.0% | Source attribute `School` (VARCHAR; publisher has not released a separate field definition). |
| `HIN_TJKM` | `VARCHAR` | 65.12% | Source attribute `HIN_TJKM` (VARCHAR; publisher has not released a separate field definition). |
| `MODE` | `VARCHAR` | 0.0% | Source attribute `MODE` (VARCHAR; publisher has not released a separate field definition). |
| `CF_TJKM` | `VARCHAR` | 0.0% | Source attribute `CF_TJKM` (VARCHAR; publisher has not released a separate field definition). |
| `Disadvanta` | `VARCHAR` | 0.0% | Source attribute `Disadvanta` (VARCHAR; publisher has not released a separate field definition). |
| `Check_` | `BIGINT` | 0.0% | Check (source field `Check_`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Privacy hygiene: redacted private property owner phone numbers from `Property_D` (3 cells).
- Clipped strictly to the Cameron County boundary polygon (removed 517 Hidalgo/Willacy out-of-county points from the RGVMPO regional FeatureServer; 6,884 Cameron County collisions retained) and converted whitespace-only strings to SQL `NULL`.
- Upstream RGVMPO defect: `Crash_Date` is missing (`NULL`) on ~60.7% of rows in the source layer, and multiple crash records can share identical snapped roadway/intersection coordinates.

## License & Provenance

- **Producer:** RGVMPO / TxDOT CRIS
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Collisions_by_Severity_RGVMAB/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Collisions_by_Severity_RGVMAB/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `7,401`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
