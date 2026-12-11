#!/usr/bin/env python3
"""Incremental scheduled dataset refresh runner for 956maps-catalog.

Probes daily or weekly datasets declared in tools/sources.json, re-ingests only
changed auto_refresh collections into an isolated staging directory, preserves
curated README.md / styles / collection metadata, enforces shrink and hygiene
gates, syncs root/subcatalog metadata + index.json, and optionally publishes
changed collections to Source Cooperative S3.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from check_upstream_updates import detect_change, probe_entry, utc_now_iso  # noqa: E402

DEFAULT_SOURCES = ROOT / "tools" / "sources.json"
DEFAULT_CATALOG = ROOT / "catalog"
VALID_CADENCES = ("daily", "weekly", "all")
DEFAULT_TARGET_956: dict[str, str] = {
    "id": "956maps",
    "public_base": "https://data.source.coop/isaaccorley/956maps",
    "hosting_url": "https://source.coop/isaaccorley/956maps",
    "browser_url": "https://956maps.com/",
    "vcs_url": "https://github.com/isaaccorley/956maps-catalog",
    "issues_url": "https://github.com/isaaccorley/956maps-catalog/issues",
}


def select_entries(
    sources: list[dict[str, Any]],
    cadence: str,
    explicit_collections: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Select entries matching requested cadence or explicit collection IDs."""
    if explicit_collections:
        wanted = {c.split("/")[-1].strip() for c in explicit_collections if c.strip()}
        return [s for s in sources if s["collection_id"] in wanted]

    out: list[dict[str, Any]] = []
    for s in sources:
        if not s.get("auto_refresh"):
            continue
        c = s.get("update_cadence") or "monthly"
        if cadence == "all" and c in ("daily", "weekly"):
            out.append(s)
        elif cadence == "daily" and c == "daily":
            out.append(s)
        elif cadence == "weekly" and c in ("daily", "weekly"):
            out.append(s)
    return out


def build_synthetic_plan(
    entry: dict[str, Any],
    existing_coll: dict[str, Any],
) -> dict[str, Any]:
    """Synthesize a self-contained catalog_plan.json for ingest_one.py."""
    providers = existing_coll.get("providers") or []
    producer = next((p for p in providers if "producer" in (p.get("roles") or [])), {})
    links = existing_coll.get("links") or []
    via_link = next((lnk for lnk in links if lnk.get("rel") == "via"), {})
    lic_link = next((lnk for lnk in links if lnk.get("rel") == "license"), {})

    plan_entry: dict[str, Any] = {
        "subcatalog": entry["subcatalog"],
        "collection_id": entry["collection_id"],
        "title": existing_coll.get("title") or entry["title"],
        "source_type": entry["source_type"],
        "urls": entry["urls"],
        "description": existing_coll.get("description") or "",
        "tags": existing_coll.get("keywords") or [],
        "producer_name": producer.get("name") or "Cameron County Public Agency",
        "source_page_url": via_link.get("href") or producer.get("url") or entry["urls"][0],
        "license": existing_coll.get("license") or "other",
        "license_url": lic_link.get("href") or producer.get("url") or DEFAULT_TARGET_956["hosting_url"],
    }
    for opt_key in (
        "where",
        "clip_to_cameron",
        "geometry_type",
        "native_crs",
        "pmtiles_max_zoom",
        "pmtiles_keep_fields",
        "row_group_rows",
        "max_record_count",
    ):
        if opt_key in entry:
            plan_entry[opt_key] = entry[opt_key]

    return {"target": dict(DEFAULT_TARGET_956), "collections": [plan_entry]}


DATE_COL_RE = re.compile(
    r"(date|_dt$|^dt_|time|timestamp|created|edited|updated|insp|eff|issued|submit|start|end|expire)",
    re.IGNORECASE,
)
EPOCH_MS_MIN = 946_684_800_000
EPOCH_MS_MAX = 2_524_608_000_000


def normalize_epoch_ms_columns(parquet_path: Path) -> bool:
    """Convert raw ArcGIS Unix epoch-ms numeric date/time columns to UTC timestamps."""
    import pyarrow as pa  # noqa: PLC0415
    import pyarrow.parquet as pq  # noqa: PLC0415

    table = pq.read_table(parquet_path)
    changed = False
    new_cols: list[pa.ChunkedArray] = []
    new_fields: list[pa.Field] = []
    for i, field in enumerate(table.schema):
        col = table.column(i)
        if DATE_COL_RE.search(field.name) and (
            pa.types.is_integer(field.type) or pa.types.is_floating(field.type)
        ):
            vals = [v for v in col.to_pylist() if v is not None]
            if vals and all(EPOCH_MS_MIN <= float(v) <= EPOCH_MS_MAX for v in vals):
                ms_vals = [int(v) if v is not None else None for v in col.to_pylist()]
                ts_type = pa.timestamp("ms", tz="UTC")
                new_cols.append(pa.chunked_array([pa.array(ms_vals, type=ts_type)]))
                new_fields.append(pa.field(field.name, ts_type, nullable=True))
                changed = True
                continue
        new_cols.append(col)
        new_fields.append(field)
    if not changed:
        return False
    out_table = pa.Table.from_arrays(new_cols, schema=pa.schema(new_fields, metadata=table.schema.metadata))
    pq.write_table(out_table, parquet_path, compression="zstd", compression_level=15)
    return True


def enforce_column_allowlist(parquet_path: Path, allowed_cols: list[str]) -> bool:
    """Drop unexpected/PII columns when entry sets keep_existing_columns."""
    import pyarrow.parquet as pq  # noqa: PLC0415

    table = pq.read_table(parquet_path)
    allowed_set = set(allowed_cols) | {"geometry", "bbox"}
    keep = [name for name in table.schema.names if name in allowed_set]
    if len(keep) == len(table.schema.names):
        return False
    filtered = table.select(keep)
    pq.write_table(filtered, parquet_path, compression="zstd", compression_level=15)
    return True


def run_hygiene_check(parquet_path: Path) -> list[str]:
    """Run PII, raw epoch-ms, and GeoParquet 1.1 hygiene checks on one file."""
    hygiene_path = ROOT / "tests" / "test_data_hygiene.py"
    if not hygiene_path.exists():
        return []
    sys.path.insert(0, str(ROOT / "tests"))
    import test_data_hygiene as hygiene  # noqa: PLC0415

    issues: list[str] = []
    issues.extend(hygiene.check_no_raw_epoch_ms(parquet_path))
    issues.extend(hygiene.check_no_pii_leaks(parquet_path))
    issues.extend(hygiene.check_valid_geometries(parquet_path))
    issues.extend(hygiene.check_geoparquet_v11_float32_bbox(parquet_path))
    return issues


def merge_preserved_metadata(
    existing_coll: dict[str, Any],
    fresh_coll: dict[str, Any],
    existing_readme: str | None,
    existing_style: dict[str, Any] | None,
    staged_dir: Path,
) -> dict[str, Any]:
    """Preserve curated descriptions, providers, README, and custom styles."""
    from stac_utils import sha256_multihash, write_json_atomic  # noqa: PLC0415

    merged = dict(fresh_coll)
    for key in ("title", "description", "keywords", "providers", "license"):
        if existing_coll.get(key):
            merged[key] = existing_coll[key]

    if existing_readme is not None:
        (staged_dir / "README.md").write_text(existing_readme)

    if existing_style is not None:
        style_path = staged_dir / "styles" / "default.json"
        if style_path.parent.is_dir():
            write_json_atomic(style_path, existing_style)
            if "style" in (merged.get("assets") or {}):
                merged["assets"]["style"]["file:size"] = style_path.stat().st_size
                merged["assets"]["style"]["file:checksum"] = sha256_multihash(style_path)

    write_json_atomic(staged_dir / "collection.json", merged)
    return merged


def refresh_one(
    entry: dict[str, Any],
    catalog_root: Path,
    allow_shrink: bool = False,
) -> dict[str, Any]:
    """Stage, validate, and atomically swap one refreshed collection."""
    from ingest_one import ingest_collection  # noqa: PLC0415
    from stac_utils import sha256_multihash  # noqa: PLC0415

    subcat = entry["subcatalog"]
    cid = entry["collection_id"]
    live_dir = catalog_root / subcat / cid
    live_coll_path = live_dir / "collection.json"
    if not live_coll_path.exists():
        raise RuntimeError(f"Missing live collection.json: {live_coll_path}")

    existing_coll = json.loads(live_coll_path.read_text())
    old_rows = int(existing_coll.get("table:row_count") or 0)
    existing_readme = (live_dir / "README.md").read_text() if (live_dir / "README.md").exists() else None
    style_file = live_dir / "styles" / "default.json"
    existing_style = json.loads(style_file.read_text()) if style_file.exists() else None

    with tempfile.TemporaryDirectory(prefix=f"refresh_{cid}_") as tmp_str:
        tmp_dir = Path(tmp_str)
        plan_path = tmp_dir / "plan.json"
        stage_root = tmp_dir / "catalog"
        profiles_dir = tmp_dir / "profiles"
        profiles_dir.mkdir(parents=True, exist_ok=True)
        plan = build_synthetic_plan(entry, existing_coll)
        plan_path.write_text(json.dumps(plan, indent=2))

        ingest_collection(
            plan_path=plan_path,
            collection_id=cid,
            catalog_root=stage_root,
            profiles_dir=profiles_dir,
            skip_sync=True,
        )

        staged_dir = stage_root / subcat / cid
        staged_parquet = staged_dir / f"{cid}.parquet"
        fresh_coll = json.loads((staged_dir / "collection.json").read_text())
        new_rows = int(fresh_coll.get("table:row_count") or 0)

        if not allow_shrink and old_rows >= 20 and new_rows < int(old_rows * 0.5):
            raise RuntimeError(
                f"Shrink guard rejected {subcat}/{cid}: rows dropped {old_rows:,} -> {new_rows:,}"
            )

        if normalize_epoch_ms_columns(staged_parquet):
            fresh_coll["assets"]["data"]["file:size"] = staged_parquet.stat().st_size
            fresh_coll["assets"]["data"]["file:checksum"] = sha256_multihash(staged_parquet)

        if entry.get("keep_existing_columns"):
            allowed = [c["name"] for c in existing_coll.get("table:columns") or [] if c.get("name")]
            if allowed and enforce_column_allowlist(staged_parquet, allowed):
                fresh_coll["assets"]["data"]["file:size"] = staged_parquet.stat().st_size
                fresh_coll["assets"]["data"]["file:checksum"] = sha256_multihash(staged_parquet)
                fresh_coll["table:columns"] = [
                    c for c in fresh_coll.get("table:columns") or [] if c.get("name") in set(allowed)
                ]

        hygiene_issues = run_hygiene_check(staged_parquet)
        if hygiene_issues:
            raise RuntimeError(f"Hygiene gate failed for {subcat}/{cid}: {hygiene_issues[:3]}")

        merged = merge_preserved_metadata(
            existing_coll=existing_coll,
            fresh_coll=fresh_coll,
            existing_readme=existing_readme,
            existing_style=existing_style,
            staged_dir=staged_dir,
        )

        # Atomic swap of staged collection artifacts into live catalog directory.
        live_dir.mkdir(parents=True, exist_ok=True)
        for src_file in staged_dir.rglob("*"):
            if not src_file.is_file():
                continue
            rel = src_file.relative_to(staged_dir)
            dest = live_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_file, dest)

        return {
            "path": f"{subcat}/{cid}",
            "collection_id": cid,
            "old_rows": old_rows,
            "new_rows": new_rows,
            "updated": merged.get("updated"),
        }


def run_cmd(cmd: list[str], label: str) -> None:
    print(f"--- {label}: {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=ROOT, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"{label} failed with exit code {res.returncode}")


def render_report(summary: dict[str, Any]) -> str:
    lines = [
        f"# Scheduled Data Refresh Report (`{summary['cadence']}`)",
        "",
        f"- **Run time (UTC):** `{summary['run_at_utc']}`",
        f"- **Probed:** {summary['probed_count']}",
        f"- **Changed upstream:** {summary['changed_count']}",
        f"- **Refreshed:** {len(summary['refreshed'])}",
        f"- **Published to S3:** {summary['published']}",
        f"- **Failures:** {len(summary['failed'])}",
        "",
    ]
    if summary["refreshed"]:
        lines.append("## Refreshed Collections")
        lines.append("")
        lines.append("| Collection | Rows (old -> new) | Updated |")
        lines.append("| --- | --- | --- |")
        for item in summary["refreshed"]:
            lines.append(
                f"| `{item['path']}` | {item['old_rows']:,} -> {item['new_rows']:,} | `{item['updated']}` |"
            )
        lines.append("")
    if summary["failed"]:
        lines.append("## Failed Collections")
        lines.append("")
        for err in summary["failed"]:
            lines.append(f"- `{err['path']}`: {err['error']}")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Incremental daily/weekly dataset refresher for 956maps-catalog.")
    parser.add_argument("--sources", type=Path, default=DEFAULT_SOURCES)
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--cadence", choices=VALID_CADENCES, default="daily")
    parser.add_argument("--collections", default="", help="Optional comma-separated collection_id overrides")
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--dry-run", action="store_true", help="Probe only; do not ingest or publish")
    parser.add_argument("--force", action="store_true", help="Refresh selected entries even if probe shows unchanged")
    parser.add_argument("--allow-shrink", action="store_true")
    parser.add_argument("--publish", action="store_true", help="Publish refreshed collections to Source Cooperative S3")
    parser.add_argument("--json-out", type=Path, default=None)
    parser.add_argument("--write-report", type=Path, default=None)
    args = parser.parse_args()

    payload = json.loads(args.sources.read_text())
    all_sources: list[dict[str, Any]] = payload["sources"]
    explicit = [c.strip() for c in args.collections.split(",") if c.strip()] if args.collections else None
    selected = select_entries(all_sources, args.cadence, explicit)

    print(f"Selected {len(selected)} collection(s) for cadence={args.cadence}")
    probe_results: dict[str, dict[str, Any]] = {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(probe_entry, e): e["collection_id"] for e in selected}
        for fut in as_completed(futs):
            res = fut.result()
            probe_results[res["collection_id"]] = res

    to_refresh: list[tuple[dict[str, Any], dict[str, Any], str]] = []
    failed: list[dict[str, str]] = []
    for entry in selected:
        cid = entry["collection_id"]
        res = probe_results[cid]
        if not res["ok"]:
            failed.append({"path": f"{entry['subcatalog']}/{cid}", "error": f"probe: {res.get('error')}"})
            continue
        is_changed, diff = detect_change(entry, res["signal"])
        if is_changed or args.force:
            to_refresh.append((entry, res["signal"], diff or "forced"))

    print(f"Probe complete: {len(to_refresh)} changed, {len(failed)} probe error(s)")
    refreshed: list[dict[str, Any]] = []
    published = False

    if not args.dry_run and to_refresh:
        for entry, live_signal, diff in to_refresh:
            rel_path = f"{entry['subcatalog']}/{entry['collection_id']}"
            print(f"Refreshing {rel_path} ({diff})...")
            try:
                info = refresh_one(entry, args.catalog_root, allow_shrink=args.allow_shrink)
                entry["baseline"] = live_signal
                entry["updated"] = info["updated"]
                refreshed.append(info)
            except Exception as exc:  # noqa: BLE001
                print(f"  ERROR refreshing {rel_path}: {exc}", file=sys.stderr)
                failed.append({"path": rel_path, "error": str(exc)})

        if refreshed:
            run_cmd([sys.executable, "tools/sync_catalog.py"], "sync_catalog")
            run_cmd([sys.executable, "tools/build_index.py"], "build_index")
            payload["generated_at_utc"] = utc_now_iso()
            args.sources.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")

            if args.publish:
                has_creds = bool(
                    os.environ.get("AWS_ACCESS_KEY_ID") and os.environ.get("AWS_SECRET_ACCESS_KEY")
                )
                if not has_creds:
                    print("note: AWS credentials absent; skipping S3 publish.", file=sys.stderr)
                else:
                    coll_paths = [item["path"] for item in refreshed]
                    run_cmd(
                        [
                            sys.executable,
                            "tools/publish_selective.py",
                            "--collections",
                            *coll_paths,
                            "--include-root",
                            "--confirm",
                        ],
                        "publish_selective",
                    )
                    published = True

    summary = {
        "run_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "cadence": args.cadence,
        "dry_run": args.dry_run,
        "probed_count": len(selected),
        "changed_count": len(to_refresh),
        "refreshed": refreshed,
        "published": published,
        "failed": failed,
    }
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(summary, indent=2) + "\n")
    if args.write_report:
        args.write_report.parent.mkdir(parents=True, exist_ok=True)
        args.write_report.write_text(render_report(summary))

    print(
        f"Done: probed={summary['probed_count']} changed={summary['changed_count']} "
        f"refreshed={len(refreshed)} published={published} failed={len(failed)}"
    )


if __name__ == "__main__":
    main()
