from __future__ import annotations

import argparse
import json
from pathlib import Path

from .manifest import verify_manifest, write_manifest
from .network import check


def main() -> None:
    parser = argparse.ArgumentParser(description="Local Xbox 360 homebrew and user-owned backup utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    network = sub.add_parser("network-check", help="Check DNS, TCP, and HTTPS connectivity")
    network.add_argument("--host", default="example.com")
    manifests = sub.add_parser("manifest", help="Create or verify a SHA-256 file manifest")
    manifest_sub = manifests.add_subparsers(dest="action", required=True)
    create = manifest_sub.add_parser("create")
    create.add_argument("directory", type=Path)
    create.add_argument("--output", type=Path, required=True)
    verify = manifest_sub.add_parser("verify")
    verify.add_argument("directory", type=Path)
    verify.add_argument("manifest", type=Path)
    args = parser.parse_args()
    if args.command == "network-check":
        print(json.dumps(check(args.host), indent=2))
    elif args.action == "create":
        write_manifest(args.directory, args.output)
        print(f"Wrote {args.output}")
    else:
        errors = verify_manifest(args.directory, args.manifest)
        if errors:
            print("\n".join(errors))
            raise SystemExit(1)
        print("Manifest verified")

