# NOAA Historic Tropical Cyclone & Hurricane Tracks (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/noaa-hurricane-tracks/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Historic tropical cyclone and hurricane tracks crossing Cameron County and the Lower Texas Coast (including Hurricane Beulah 1967, Allen 1980, Dolly 2008, and Hanna 2020), clipped to the Cameron County study area.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/noaa-hurricane-tracks/noaa-hurricane-tracks.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `om` | `VARCHAR` | 0.0% | Windstorm Number (source field `om`). |
| `edat` | `VARCHAR` | 0.0% | End Date (source field `edat`). |
| `mt` | `VARCHAR` | 0.0% | Magnitude Type (source field `mt`). |
| `date` | `VARCHAR` | 0.0% | Date (Year, Month, Day) (source field `date`). |
| `time` | `VARCHAR` | 0.0% | Event Time String (source field `time`). |
| `st` | `VARCHAR` | 0.0% | State Abbreviation Code (source field `st`). |
| `etime` | `VARCHAR` | 0.0% | End Time (source field `etime`). |
| `OBJECTID` | `BIGINT` | 0.0% | Object ID (source field `OBJECTID`). |
| `wid` | `BIGINT` | 0.0% | Windstorm Path Width (Yards) (source field `wid`). |
| `len` | `BIGINT` | 0.0% | Windstorm Path Length (Miles) (source field `len`). |
| `elon` | `DOUBLE` | 0.0% | Ending Longitude Coordinate (source field `elon`). |
| `elat` | `DOUBLE` | 0.0% | Ending Latitude Coordinate (source field `elat`). |
| `slon` | `DOUBLE` | 0.0% | Starting Longitude Coordinate (source field `slon`). |
| `slat` | `DOUBLE` | 0.0% | Starting Latitude Coordinate (source field `slat`). |
| `closs` | `BIGINT` | 0.0% | Crop Loss (in millions of dollars) (source field `closs`). |
| `inj` | `BIGINT` | 0.0% | Total Injury Count (source field `inj`). |
| `fat` | `BIGINT` | 0.0% | Total Fatalities Count (source field `fat`). |
| `mag` | `BIGINT` | 0.0% | Windstorm Speed (Knots) (source field `mag`). |
| `stn` | `BIGINT` | 0.0% | State Numeric Identifier (source field `stn`). |
| `stf` | `BIGINT` | 0.0% | State Federal Information Processing Standards (FIPS) Code (source field `stf`). |
| `tz` | `BIGINT` | 0.0% | Time Zone Code (source field `tz`). |
| `dy` | `BIGINT` | 0.0% | Day of Occurrence (source field `dy`). |
| `mo` | `BIGINT` | 0.0% | Month of Occurrence (source field `mo`). |
| `yr` | `BIGINT` | 0.0% | Year of Occurrence (source field `yr`). |
| `loss` | `DOUBLE` | 0.0% | Property Damage Loss (in millions of dollars) (source field `loss`). |
| `Date_Calc` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Standardized Event Date (source field `Date_Calc`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Length`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** NOAA National Hurricane Center (NHC) / IBTrACS via HIFLD
- **Upstream source:** [https://www.nhc.noaa.gov/data/](https://www.nhc.noaa.gov/data/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 152
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.
