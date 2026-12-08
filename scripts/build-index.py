#!/usr/bin/env python3
"""Build and verify index.json from templates/*/meta.json and template.json.

Usage:
  python3 scripts/build-index.py               # regenerate index.json
  python3 scripts/build-index.py --check       # fail if index.json is out of date
  python3 scripts/build-index.py --validate    # also validate every template with `dukcut`
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
INDEX_PATH = ROOT / "index.json"

REQUIRED_META = ("id", "name", "kind", "summary")
VALID_KINDS = ("project", "block")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_provides(template_data: dict) -> dict:
    provides = {}
    for key in ("compositions", "styles", "variants"):
        section = template_data.get(key)
        if isinstance(section, dict) and section:
            provides[key] = sorted(section.keys())
    tracks = template_data.get("tracks")
    if isinstance(tracks, list) and tracks:
        ids = [t["id"] for t in tracks if isinstance(t, dict) and isinstance(t.get("id"), str)]
        if ids:
            provides["tracks"] = ids
    return provides


def extract_variables(template_data: dict) -> list[dict]:
    raw_vars = template_data.get("$vars")
    if not isinstance(raw_vars, dict):
        return []
    out = []
    for name in sorted(raw_vars.keys()):
        spec = raw_vars[name]
        if not isinstance(spec, dict):
            raise ValueError(f"$vars/{name} must be an object")
        unknown = set(spec.keys()) - {"default", "description"}
        if unknown:
            raise ValueError(f"$vars/{name} has unknown keys: {sorted(unknown)}")
        entry = {
            "name": name,
            "required": "default" not in spec,
            "default": spec.get("default", None),
        }
        if "description" in spec and isinstance(spec["description"], str):
            entry["description"] = spec["description"]
        out.append(entry)
    return out


def build_index() -> dict:
    if not TEMPLATES_DIR.is_dir():
        raise SystemExit(f"missing {TEMPLATES_DIR}")

    entries = []
    seen_ids = set()

    for template_dir in sorted(p for p in TEMPLATES_DIR.iterdir() if p.is_dir()):
        meta_path = template_dir / "meta.json"
        template_path = template_dir / "template.json"
        readme_path = template_dir / "README.md"

        if not meta_path.is_file():
            raise ValueError(f"{template_dir.name}: missing meta.json")
        if not template_path.is_file():
            raise ValueError(f"{template_dir.name}: missing template.json")

        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        template_data = json.loads(template_path.read_text(encoding="utf-8"))

        for field in REQUIRED_META:
            if not meta.get(field):
                raise ValueError(f"{meta_path}: missing required field {field!r}")
        if meta["id"] != template_dir.name:
            raise ValueError(
                f"{meta_path}: id {meta['id']!r} must match directory name {template_dir.name!r}"
            )
        if meta["kind"] not in VALID_KINDS:
            raise ValueError(f"{meta_path}: kind must be one of {VALID_KINDS}")
        if meta["id"] in seen_ids:
            raise ValueError(f"duplicate template id {meta['id']!r}")
        seen_ids.add(meta["id"])

        entry = {
            "id": meta["id"],
            "name": meta["name"],
            "kind": meta["kind"],
            "summary": meta["summary"],
        }
        if meta.get("description"):
            entry["description"] = meta["description"]
        if meta.get("tags"):
            entry["tags"] = list(meta["tags"])
        if meta.get("aspect"):
            entry["aspect"] = list(meta["aspect"])
        if meta.get("duration") is not None:
            entry["duration"] = meta["duration"]
        if meta.get("pairs_with"):
            entry["pairs_with"] = list(meta["pairs_with"])

        provides = extract_provides(template_data)
        if provides:
            entry["provides"] = provides

        variables = extract_variables(template_data)
        if variables:
            entry["variables"] = variables

        if meta.get("author"):
            entry["author"] = meta["author"]

        entry["path"] = f"templates/{template_dir.name}/template.json"
        if readme_path.is_file():
            entry["readme"] = f"templates/{template_dir.name}/README.md"
        entry["sha256"] = sha256_file(template_path)

        entries.append(entry)

    # Verify pairs_with references exist
    for entry in entries:
        for peer in entry.get("pairs_with", []):
            if peer not in seen_ids:
                raise ValueError(
                    f"template {entry['id']!r} lists unknown pairs_with entry {peer!r}"
                )

    return {
        "version": 1,
        "repository": "dukcut/templates",
        "templates": entries,
    }


def validate_with_dukcut(index: dict, dukcut_bin: str) -> None:
    projects = [e["id"] for e in index["templates"] if e["kind"] == "project"]
    host = projects[0] if projects else None
    for entry in index["templates"]:
        tid = entry["id"]
        if any(v["required"] for v in entry.get("variables", [])):
            print(f"skip  {tid} (has required variables)")
            continue
        if entry["kind"] == "project":
            cmd = [dukcut_bin, "--json", "templates", "use", tid, "--registry", str(ROOT)]
        elif host:
            flag = "--append" if "outro" in entry.get("tags", []) else "--with"
            cmd = [
                dukcut_bin,
                "--json",
                "templates",
                "use",
                host,
                flag,
                tid,
                "--registry",
                str(ROOT),
            ]
        else:
            continue
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise SystemExit(
                f"validation failed for {tid}:\nstdout: {proc.stdout}\nstderr: {proc.stderr}"
            )
        print(f"ok    {tid}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Fail if index.json differs")
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate every template with `dukcut templates use`",
    )
    parser.add_argument(
        "--dukcut",
        default=os.environ.get("DUKCUT_BIN", "dukcut"),
        help="Path to dukcut binary (default: $DUKCUT_BIN or dukcut)",
    )
    args = parser.parse_args()

    index = build_index()
    rendered = json.dumps(index, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not INDEX_PATH.is_file():
            print("index.json is missing; run python3 scripts/build-index.py", file=sys.stderr)
            return 1
        current = INDEX_PATH.read_text(encoding="utf-8")
        if current != rendered:
            print("index.json is out of date; run python3 scripts/build-index.py", file=sys.stderr)
            return 1
        print(f"ok  index.json is up to date ({len(index['templates'])} templates)")
    else:
        INDEX_PATH.write_text(rendered, encoding="utf-8")
        print(f"wrote index.json ({len(index['templates'])} templates)")

    if args.validate:
        validate_with_dukcut(index, args.dukcut)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
