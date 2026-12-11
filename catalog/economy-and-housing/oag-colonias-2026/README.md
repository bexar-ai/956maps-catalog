# Texas Office of the Attorney General (OAG) Colonias Boundaries (2026)

**[Open in data browser](https://956maps.com/#/economy-and-housing/oag-colonias-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

26 Texas Office of the Attorney General (OAG) colonias boundary polygons strictly intersecting Cameron County (2026 sub-regional webmap layer covering northwestern Cameron County).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/oag-colonias-2026/oag-colonias-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | FID (source field `OBJECTID`). |
| `COMM_NM` | `VARCHAR` | 7.69% | Community Name (source field `COMM_NM`). |
| `ALTERNATEN` | `VARCHAR` | 53.85% | Alternate Name (source field `ALTERNATEN`). |
| `COLONIA_NM` | `VARCHAR` | 11.54% | Source attribute `COLONIA_NM` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Clipped strictly to the Cameron County boundary polygon (removed 13 Hidalgo County spillover polygons from the original 39-row bbox extract; 26 Cameron County polygons retained).
- Upstream coverage limitation: the source Halff/OAG webmap FeatureServer (`WEBMAP_COMMUNITY_OAG_Colonias_20261016/FeatureServer/34`, 198 regional features) covers only a northwestern Cameron County study area (~26.22–26.37°N) and omits Brownsville, San Benito, and Los Fresnos colonias. For countywide Cameron County coverage (172 colonias with Red/Yellow/Green classification), use `tx-oag-colonias-2020`.

## License & Provenance

- **Producer:** Texas Office of the Attorney General / Halff
- **Upstream source:** [https://services.arcgis.com/1oF9XVrVYcFTsAKj/arcgis/rest/services/WEBMAP_COMMUNITY_OAG_Colonias_20261016/FeatureServer/34](https://services.arcgis.com/1oF9XVrVYcFTsAKj/arcgis/rest/services/WEBMAP_COMMUNITY_OAG_Colonias_20261016/FeatureServer/34)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `39`
- **Mirror sync timestamp:** See `updated` in `collection.json`.
