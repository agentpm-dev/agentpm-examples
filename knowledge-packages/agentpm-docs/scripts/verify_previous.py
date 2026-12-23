"""Record a real trusted old-release install before preparing the successor."""

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="agentpm")
    parser.add_argument("--recheck", action="store_true")
    args = parser.parse_args()
    folder = ROOT / ".verification/previous-consumer"
    folder.mkdir(parents=True, exist_ok=True)
    command = [
        args.cli,
        "install",
        "@zack/agentpm-docs@0.1.1",
        "--require-signature",
        "--require-attestation",
    ]
    if args.recheck:
        command.append("--frozen")
    subprocess.run(
        command, cwd=folder, env={**os.environ, "AGENTPM_TELEMETRY": "0"}, check=True
    )
    manifest = next(
        path
        for path in folder.rglob("agent.json")
        if json.loads(path.read_bytes()).get("name") == "agentpm-docs"
    )
    package = manifest.parent
    data = json.loads(manifest.read_bytes())
    assert data["version"] == "0.1.1"
    paths = [manifest, *(package / "knowledge").rglob("*")]
    hashes = {
        str(path.relative_to(package)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in paths
        if path.is_file()
    }
    receipt = {
        "package": "@zack/agentpm-docs@0.1.1",
        "command": command,
        "lock": json.loads((folder / "agent.lock").read_bytes()),
        "installed_files_sha256": hashes,
    }
    if args.recheck:
        original = json.loads(
            (ROOT / ".verification/previous-release.json").read_bytes()
        )
        if (
            original["installed_files_sha256"] != hashes
            or original["lock"]["packages"] != receipt["lock"]["packages"]
        ):
            raise ValueError(
                "Previous published release changed during successor preparation"
            )
    filename = (
        "previous-release-recheck.json" if args.recheck else "previous-release.json"
    )
    (ROOT / ".verification" / filename).write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"Verified previous release: {len(hashes)} immutable installed files")


if __name__ == "__main__":
    main()
