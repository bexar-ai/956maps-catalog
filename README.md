# 956maps-catalog

**[Open in data browser](https://956maps.com/) · [Source repository](https://github.com/isaaccorley/956maps-catalog) · [Report a problem](https://github.com/isaaccorley/956maps-catalog/issues) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

Git-backed [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data catalog for Cameron County, Texas (Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, Starbase).

- **Published STAC root:** `https://data.source.coop/isaaccorley/956maps/catalog.json`
- **Data browser:** `https://956maps.com/`
- **Source Cooperative hosting:** `https://source.coop/isaaccorley/956maps`
- **Upstream portal bugs & caveats:** [catalog/UPSTREAM_BUGS.md](catalog/UPSTREAM_BUGS.md)

## Repository Layout

- `catalog/` — Published STAC metadata (`catalog.json`, `collection.json`, `index.json`), `README.md`, `AGENTS.md`, `UPSTREAM_BUGS.md`, MapLibre styles, thumbnails, and logo (large `.parquet` / `.pmtiles` / `.tif` data files are gitignored and synced to Source Cooperative).
- `tools/` — Ingestion (`ingest_one.py`), catalog synchronization (`sync_catalog.py`), index builder (`build_index.py`), style generator (`generate_styles.py`), Parquet repartitioning (`repack_parquet.py`), and Source Cooperative publish scripts (`publish.py`, `publish_selective.py`, `upload_data.py`).
- `tests/` — Link, publish, STAC validity, and `rashid` Portolan v0.3.0 conformance gates.

## Commands

```bash
# Install Python 3.13 toolchain
uv sync --python 3.13

# Ingest one collection from catalog_plan.json
uv run --python 3.13 tools/ingest_one.py --plan work/catalog_plan.json --collection <collection-id>

# Sync catalog links and build index.json
uv run --python 3.13 tools/sync_catalog.py
uv run --python 3.13 tools/build_index.py

# Lint and validate conformance
uv run --python 3.13 ruff check tools/*.py tests/*.py
uv run --python 3.13 rashid check catalog/ --no-data --summary
uv run --python 3.13 tests/run_all.py

# Dry-run and publish to Source Cooperative
uv run --python 3.13 tools/publish.py
uv run --python 3.13 tools/publish.py --confirm
```
