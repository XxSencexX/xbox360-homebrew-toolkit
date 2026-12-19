import json

from xbox360_toolkit.manifest import create_manifest, verify_manifest


def test_manifest_round_trip(tmp_path):
    (tmp_path / "hello.txt").write_text("hello", encoding="utf-8")
    manifest = create_manifest(tmp_path)
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert verify_manifest(tmp_path, path) == ["unexpected: manifest.json"]


def test_manifest_detects_changes(tmp_path):
    payload = tmp_path / "game-homebrew.bin"
    payload.write_bytes(b"owned content")
    manifest = create_manifest(tmp_path)
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(manifest), encoding="utf-8")
    payload.write_bytes(b"modified")
    assert verify_manifest(tmp_path, path) == ["changed: game-homebrew.bin", "unexpected: manifest.json"]

