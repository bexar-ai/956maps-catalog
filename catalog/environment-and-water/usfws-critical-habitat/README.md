# USFWS Endangered & Threatened Species Critical Habitat (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/usfws-critical-habitat/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. Fish and Wildlife Service (USFWS) Endangered Species Act Critical Habitat polygons in Cameron County: Final Critical Habitat for Piping Plover (Charadrius melodus) along Boca Chica, Brazos Island, and South Padre Island beaches and wind-tidal flats, plus Proposed Critical Habitat for Rufa Red Knot (Calidris canutus rufa).

## Data Notes

- Endangered Ocelot (*Leopardus pardalis*) and Gulf Coast Jaguarundi (*Herpailurus yagouaroundi*) do not have USFWS-designated Critical Habitat polygons under the ESA; map their core Cameron County refuge habitat via `usfws-wildlife-refuges` (Laguna Atascosa NWR & Lower Rio Grande Valley NWR) and `tpwd-state-parks-wmas` (Las Palomas WMA).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-critical-habitat/usfws-critical-habitat.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `singlmulti` | `VARCHAR` | 0.0% | Source attribute `singlmulti` (VARCHAR; publisher has not released a separate field definition). |
| `comname` | `VARCHAR` | 0.0% | Source attribute `comname` (VARCHAR; publisher has not released a separate field definition). |
| `sciname` | `VARCHAR` | 0.0% | Source attribute `sciname` (VARCHAR; publisher has not released a separate field definition). |
| `spcode` | `VARCHAR` | 0.0% | Source attribute `spcode` (VARCHAR; publisher has not released a separate field definition). |
| `vipcode` | `VARCHAR` | 0.0% | Source attribute `vipcode` (VARCHAR; publisher has not released a separate field definition). |
| `entity_id` | `BIGINT` | 0.0% | Source attribute `entity_id` (BIGINT; publisher has not released a separate field definition). |
| `unit` | `VARCHAR` | 0.0% | Source attribute `unit` (VARCHAR; publisher has not released a separate field definition). |
| `subunit` | `VARCHAR` | 0.0% | Source attribute `subunit` (VARCHAR; publisher has not released a separate field definition). |
| `unitname` | `VARCHAR` | 0.0% | Source attribute `unitname` (VARCHAR; publisher has not released a separate field definition). |
| `subunitname` | `VARCHAR` | 0.0% | Source attribute `subunitname` (VARCHAR; publisher has not released a separate field definition). |
| `status` | `VARCHAR` | 0.0% | Source attribute `status` (VARCHAR; publisher has not released a separate field definition). |
| `leadoffice` | `BIGINT` | 0.0% | Source attribute `leadoffice` (BIGINT; publisher has not released a separate field definition). |
| `coopoffice` | `VARCHAR` | 0.0% | Source attribute `coopoffice` (VARCHAR; publisher has not released a separate field definition). |
| `coopofmore` | `VARCHAR` | 0.0% | Source attribute `coopofmore` (VARCHAR; publisher has not released a separate field definition). |
| `fedreg` | `VARCHAR` | 0.0% | Source attribute `fedreg` (VARCHAR; publisher has not released a separate field definition). |
| `pubdate` | `VARCHAR` | 0.0% | Source attribute `pubdate` (VARCHAR; publisher has not released a separate field definition). |
| `effectdate` | `VARCHAR` | 0.0% | Source attribute `effectdate` (VARCHAR; publisher has not released a separate field definition). |
| `vacatedate` | `VARCHAR` | 0.0% | Source attribute `vacatedate` (VARCHAR; publisher has not released a separate field definition). |
| `accuracy` | `VARCHAR` | 0.0% | Source attribute `accuracy` (VARCHAR; publisher has not released a separate field definition). |
| `source_id` | `BIGINT` | 0.0% | Source attribute `source_id` (BIGINT; publisher has not released a separate field definition). |
| `objectid_1` | `BIGINT` | 0.0% | Source attribute `objectid_1` (BIGINT; publisher has not released a separate field definition). |
| `listing_status` | `VARCHAR` | 0.0% | Source attribute `listing_status` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `designation_status` | `VARCHAR` | 0.0% | ESA Critical Habitat rule status (`Final` or `Proposed`). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Fish and Wildlife Service (USFWS ECOS)
- **Upstream source:** [https://ecos.fws.gov/ecp/report/table/critical-habitat.html](https://ecos.fws.gov/ecp/report/table/critical-habitat.html)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 2
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.
