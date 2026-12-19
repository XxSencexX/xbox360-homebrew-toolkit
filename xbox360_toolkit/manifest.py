from __future__ import annotations

import hashlib
import json
from pathlib import Path


def sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def create_manifest(root: Path) -> dict:
    root = root.resolve()
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")
    files = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        files.append({"path": path.relative_to(root).as_posix(), "size": path.stat().st_size, "sha256": sha256(path)})
    return {"format": 1, "root": root.name, "files": files}


def write_manifest(root: Path, output: Path) -> None:
    output.write_text(json.dumps(create_manifest(root), indent=2) + "\n", encoding="utf-8")


def verify_manifest(root: Path, manifest_path: Path) -> list[str]:
    expected = json.loads(manifest_path.read_text(encoding="utf-8"))
    actual = create_manifest(root)
    expected_files = {item["path"]: item for item in expected.get("files", [])}
    actual_files = {item["path"]: item for item in actual["files"]}
    errors = []
    for name in sorted(expected_files.keys() - actual_files.keys()):
        errors.append(f"missing: {name}")
    for name in sorted(actual_files.keys() - expected_files.keys()):
        errors.append(f"unexpected: {name}")
    for name in sorted(expected_files.keys() & actual_files.keys()):
        if expected_files[name]["sha256"] != actual_files[name]["sha256"]:
            errors.append(f"changed: {name}")
    return errors

