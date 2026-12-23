"""Build with the real CLI, inspect the archive and repeat the query suite offline."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="agentpm")
    parser.add_argument("--query-vectors", type=Path, required=True)
    args = parser.parse_args()
    out = ROOT / ".verification"
    out.mkdir(exist_ok=True)

    def command(label, argv, allow_review=False):
        result = subprocess.run(
            argv,
            cwd=ROOT,
            env={**os.environ, "AGENTPM_TELEMETRY": "0"},
            capture_output=True,
            text=True,
            timeout=180,
        )
        (out / (label + ".log")).write_text(result.stdout + result.stderr)
        if result.returncode not in ([0, 1] if allow_review else [0]):
            raise RuntimeError(f"{label} failed; inspect its verification log")
        return result

    command("knowledge-build", [args.cli, "knowledge", "build"])
    command("lint", [args.cli, "lint"])
    inspection = json.loads(
        command("inspect", [args.cli, "knowledge", "inspect", ".", "--json"]).stdout
    )
    assert inspection["manifest_metadata_fresh"] and inspection["index"]["fresh"]
    command("publish-dry-run", [args.cli, "publish", "--dry-run"])
    value = json.loads(
        command(
            "package",
            [args.cli, "package", "--output", str(out / "build"), "--machine"],
        ).stdout
    )
    archive = out / "build" / value["build"]["artifact_path"]
    archive_sha = digest(archive)
    extracted = out / ("artifact-" + archive_sha[:12])
    extracted.mkdir(exist_ok=True)
    with tarfile.open(archive) as bundle:
        for member in bundle.getmembers():
            if (
                not member.isfile()
                or member.name.startswith("/")
                or ".." in Path(member.name).parts
            ):
                raise ValueError("Unsafe package member")
        bundle.extractall(extracted, filter="data")
    command(
        "packaged-lint",
        [
            args.cli,
            "lint",
            str(extracted / "agent.json"),
            "--apds",
            "packaged",
            "--package-root",
            str(extracted),
        ],
    )
    archived_inspection = json.loads(
        command(
            "packaged-inspect",
            [args.cli, "knowledge", "inspect", str(extracted), "--json"],
        ).stdout
    )
    assert archived_inspection["build"] == inspection["build"]
    assert archived_inspection["manifest_metadata_fresh"]
    assert archived_inspection["index"]["fresh"]
    assert (extracted / "README.md").read_bytes() == (ROOT / "README.md").read_bytes()
    provenance = json.loads(
        (extracted / "knowledge/provenance/sources-manifest.json").read_bytes()
    )
    for path, source in provenance["source_bundle"].items():
        if Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError("Unsafe frozen bundle path")
        assert hashlib.sha256(source["utf8"].encode()).hexdigest() == source["sha256"]
    for source in provenance["sources"]:
        assert (
            provenance["source_bundle"][source["normalized_path"]]["sha256"]
            == source["normalized_sha256"]
        )
    assert provenance["embedding_provenance"]["vectors_sha256"] == digest(
        extracted / "knowledge/embeddings/default.f32"
    )

    suites = {}
    for name, target in [("source", ROOT), ("packaged", extracted)]:
        folder = out / ("queries-" + name + "-verified")
        # Exit 1 can mean either an expected retrieval miss or a real failure.
        # A failed run must not accidentally reuse a receipt from an older build.
        (folder / "results.json").unlink(missing_ok=True)
        command(
            "queries-" + name,
            [
                sys.executable,
                str(ROOT / "scripts/query_examples.py"),
                "--cli",
                args.cli,
                "--target",
                str(target),
                "--reuse-vectors",
                str(args.query_vectors.resolve()),
                "--output",
                str(folder),
            ],
            allow_review=True,
        )
        suites[name] = json.loads((folder / "results.json").read_bytes())
    for local, packaged in zip(
        suites["source"]["checks"], suites["packaged"]["checks"], strict=True
    ):
        assert local["query"] == packaged["query"]
        assert local["results"] == packaged["results"], local["id"]

    verification = ROOT / "verification"
    verification.mkdir(exist_ok=True)
    checks = []
    for row in suites["packaged"]["checks"]:
        checks.append(
            {
                key: row[key]
                for key in [
                    "id",
                    "query",
                    "sources",
                    "terms",
                    "passed",
                    "missing_terms",
                ]
            }
            | {
                "results": [
                    {
                        key: hit[key]
                        for key in [
                            "score",
                            "source_id",
                            "source_uri",
                            "text",
                            "chunk_metadata",
                        ]
                    }
                    for hit in row["results"]
                ]
            }
        )
    (verification / "query-results.json").write_text(
        json.dumps(
            {
                "scope": "Actual CLI queries against source and real extracted CLI archive; identical results. No postfilter; top five, manifest threshold 0.35.",
                "checks": checks,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )
    summary = {
        "package": "@zack/agentpm-docs@0.1.2",
        "artifact_sha256": archive_sha,
        "artifact_bytes": archive.stat().st_size,
        "cli": command("cli-version", [args.cli, "--version"]).stdout.strip(),
        "build": inspection["build"],
        "edition_digest": provenance["edition_digest"],
        "source_count": len(provenance["sources"]),
        "queries": len(checks),
        "direct_expectations_met": sum(row["passed"] for row in checks),
        "needs_query_refinement": [row["id"] for row in checks if not row["passed"]],
        "source_archive_query_parity": True,
        "complete_packaged_source_bundle_verified": True,
        "packaged_apds": "conformant",
        "publish_dry_run": "passed",
        "published": False,
        "post_publication_clean_install": "Pending owner publication",
    }
    (verification / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
