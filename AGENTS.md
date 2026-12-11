# Repository Guide — `956maps-catalog`

This repository manages the metadata, ingestion tools, and validation gates for the **956maps** Cameron County, Texas Open Data Portolan catalog (`v0.3.0`).

## Geography & Defaults

- **Area:** Cameron County, Texas (FIPS `48061` — Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, Los Fresnos, La Feria, Starbase / Boca Chica)
- **WGS84 Bounding Box:** `[-97.92, 25.82, -97.10, 26.44]` (center `[-97.50, 26.14]`)
- **Texas State Plane CRS:** `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:6586` (NAD83(2011) / Texas South, US survey feet); UTM zone `EPSG:32614`

## Publication Model

- Metadata (`catalog/**`) is tracked in Git and synced 1:1 to `s3://isaaccorley/956maps` on Source Cooperative via `tools/publish.py --confirm` or `tools/publish_selective.py --confirm` (using `~/.aws/config` profile `source-coop-ftw-upload` with endpoint `https://data.source.coop`).
- Large data assets (`*.parquet`, `*.pmtiles`, `*.tif`) live beside their `collection.json` locally (gitignored) and publish to the same prefix on Source Cooperative. Do not mix `portolan push` and `tools/publish.py` on the same catalog; this repository uses `tools/publish.py` / `tools/publish_selective.py`.
- `tools/publish.py` and `tools/publish_selective.py` never delete remote objects. Prune stale objects explicitly after verifying against a diff.

## Rules

- Do not use `from __future__ import annotations` in Python files.
- Keep `catalog/` conformant with Portolan `v0.3.0` (`uv run --python 3.13 rashid check catalog/` must pass with zero errors).
- Run `uv run --python 3.13 tests/run_all.py` and `uv run --python 3.13 ruff check tools/*.py tests/*.py` before committing or publishing.
- Source Cooperative Markdown files (`catalog/**/*.md`) MUST remain neutral hosting documentation: do not include personal/organization branding or repository links anywhere in `catalog/**/*.md`. Only reference `https://source.coop/isaaccorley/956maps`, `https://data.source.coop/isaaccorley/956maps`, and `https://956maps.com/`.
- Every factual claim in `catalog/**/README.md` and `catalog/**/AGENTS.md` must be attested, researched with a link, or derived from the full published dataset.
