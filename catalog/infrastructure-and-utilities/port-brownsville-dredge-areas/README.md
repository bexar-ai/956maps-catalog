# Port of Brownsville / BIH Dredged Material Placement Areas

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/port-brownsville-dredge-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

8 dredged material placement area polygons along the Brownsville Ship Channel (layer 2).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/port-brownsville-dredge-areas/port-brownsville-dredge-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PA_ID` | `VARCHAR` | 0.0% | Source attribute `PA_ID` (VARCHAR; publisher has not released a separate field definition). |
| `PA_Alias` | `VARCHAR` | 0.0% | Source attribute `PA_Alias` (VARCHAR; publisher has not released a separate field definition). |
| `RE_Name` | `INTEGER` | 100.0% | Source attribute `RE_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Project` | `VARCHAR` | 0.0% | Source attribute `Project` (VARCHAR; publisher has not released a separate field definition). |
| `Type` | `VARCHAR` | 0.0% | Source attribute `Type` (VARCHAR; publisher has not released a separate field definition). |
| `Status` | `VARCHAR` | 0.0% | Source attribute `Status` (VARCHAR; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `Confinemen` | `INTEGER` | 100.0% | Source attribute `Confinemen` (VARCHAR; publisher has not released a separate field definition). |
| `Constructi` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `Constructi` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Levee_Heig` | `BIGINT` | 0.0% | Source attribute `Levee_Heig` (BIGINT; publisher has not released a separate field definition). |
| `Levee_Elev` | `BIGINT` | 0.0% | Source attribute `Levee_Elev` (BIGINT; publisher has not released a separate field definition). |
| `Interior_E` | `BIGINT` | 0.0% | Source attribute `Interior_E` (BIGINT; publisher has not released a separate field definition). |
| `Net_Elevat` | `BIGINT` | 0.0% | Source attribute `Net_Elevat` (BIGINT; publisher has not released a separate field definition). |
| `Area_ft` | `BIGINT` | 0.0% | Source attribute `Area_ft` (BIGINT; publisher has not released a separate field definition). |
| `Area_acre` | `BIGINT` | 0.0% | Source attribute `Area_acre` (BIGINT; publisher has not released a separate field definition). |
| `Perimeter_` | `BIGINT` | 0.0% | Source attribute `Perimeter_` (BIGINT; publisher has not released a separate field definition). |
| `Capacity` | `BIGINT` | 0.0% | Source attribute `Capacity` (BIGINT; publisher has not released a separate field definition). |
| `Elevation_` | `INTEGER` | 100.0% | Source attribute `Elevation_` (VARCHAR; publisher has not released a separate field definition). |
| `Elevation1` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `Elevation1` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Elevatio_1` | `BIGINT` | 0.0% | Source attribute `Elevatio_1` (BIGINT; publisher has not released a separate field definition). |
| `RE_Tract_S` | `INTEGER` | 100.0% | Source attribute `RE_Tract_S` (VARCHAR; publisher has not released a separate field definition). |
| `RE_Easemen` | `INTEGER` | 100.0% | Source attribute `RE_Easemen` (VARCHAR; publisher has not released a separate field definition). |
| `RE_Easem_1` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `RE_Easem_1` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `RE_Comment` | `INTEGER` | 100.0% | Source attribute `RE_Comment` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `ProjectNam` | `VARCHAR` | 0.0% | Source attribute `ProjectNam` (VARCHAR; publisher has not released a separate field definition). |
| `Segment` | `VARCHAR` | 0.0% | Source attribute `Segment` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream ArcGIS/Excel OLE zero-date placeholders (`1899-12-30T00:00:00Z`) in `Constructi`, `Elevation1`, and `RE_Easem_1` were nulled so temporal metadata reflects actual data rather than 1899 placeholders.
- Upstream numeric engineering fields (`Levee_Heig`, `Levee_Elev`, `Interior_E`, `Net_Elevat`, `Area_ft`, `Area_acre`, `Perimeter_`, `Capacity`, `Elevatio_1`) are constant `0` in the source USACE layer.

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers Galveston District
- **Upstream source:** [https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/2](https://services5.arcgis.com/1Q69X8bhNiDzwAVJ/arcgis/rest/services/Brazos_Island_Harbor_Channel_Improvement_Project/FeatureServer/2)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `8`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
