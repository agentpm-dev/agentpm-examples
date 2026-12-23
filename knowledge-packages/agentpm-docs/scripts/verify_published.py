"""Verify a real Registry installation against the tested Knowledge candidate."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = "@zack/agentpm-docs@0.1.2"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="agentpm")
    parser.add_argument("--query-vectors", type=Path, required=True)
    args = parser.parse_args()
    out = ROOT / ".verification"
    out.mkdir(exist_ok=True)
    consumer = Path(tempfile.mkdtemp(prefix="published-consumer-", dir=out))

    def command(label, argv, cwd=consumer):
        result = subprocess.run(
            argv,
            cwd=cwd,
            env={**os.environ, "AGENTPM_TELEMETRY": "0"},
            capture_output=True,
            text=True,
            timeout=240,
        )
        (consumer / (label + ".log")).write_text(result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError(f"{label} failed; inspect {consumer.name}/{label}.log")
        return result

    command(
        "install",
        [args.cli, "install", SPEC, "--require-signature", "--require-attestation"],
    )
    manifests = [
        path
        for path in consumer.rglob("agent.json")
        if json.loads(path.read_bytes()).get("name") == "agentpm-docs"
    ]
    assert len(manifests) == 1
    installed = manifests[0].parent
    assert json.loads(manifests[0].read_bytes())["version"] == "0.1.2"
    summary = json.loads((ROOT / "verification/summary.json").read_bytes())
    candidate = out / ("artifact-" + summary["artifact_sha256"][:12])
    assert candidate.is_dir(), "Tested extracted candidate is required"
    expected = {
        str(path.relative_to(candidate)): digest(path)
        for path in candidate.rglob("*")
        if path.is_file()
    }
    for relative, sha in expected.items():
        assert digest(installed / relative) == sha, relative

    inspection = json.loads(
        command("inspect", [args.cli, "knowledge", "inspect", SPEC, "--json"]).stdout
    )
    assert inspection["build"] == summary["build"]
    assert inspection["manifest_metadata_fresh"] and inspection["index"]["fresh"]
    command(
        "packaged-lint",
        [
            args.cli,
            "lint",
            str(installed / "agent.json"),
            "--apds",
            "packaged",
            "--package-root",
            str(installed),
        ],
    )
    provenance = json.loads(
        (installed / "knowledge/provenance/sources-manifest.json").read_bytes()
    )
    assert provenance["edition_digest"] == summary["edition_digest"]
    assert len(provenance["sources"]) == 98
    assert len([s for s in provenance["sources"] if s.get("edition") == "v0.2"]) == 85
    for source in provenance["source_bundle"].values():
        assert hashlib.sha256(source["utf8"].encode()).hexdigest() == source["sha256"]
    lock_before = json.loads((consumer / "agent.lock").read_bytes())
    command(
        "frozen-install",
        [
            args.cli,
            "install",
            SPEC,
            "--require-signature",
            "--require-attestation",
            "--frozen",
        ],
    )
    lock = json.loads((consumer / "agent.lock").read_bytes())
    assert lock["packages"] == lock_before["packages"]
    for relative, sha in expected.items():
        assert digest(installed / relative) == sha, relative

    query_out = consumer / "queries"
    # Retrieval expectation misses return 1; unexpected errors must not be
    # mistaken for that result. A new consumer has no prior receipt to reuse.
    process = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/query_examples.py"),
            "--cli",
            args.cli,
            "--target",
            str(installed),
            "--reuse-vectors",
            str(args.query_vectors.resolve()),
            "--output",
            str(query_out),
        ],
        capture_output=True,
        text=True,
        timeout=240,
    )
    (consumer / "queries.log").write_text(process.stdout + process.stderr)
    assert process.returncode in (0, 1)
    actual = json.loads((query_out / "results.json").read_bytes())
    baseline = json.loads((ROOT / "verification/query-results.json").read_bytes())
    for old, new in zip(baseline["checks"], actual["checks"], strict=True):
        assert old["query"] == new["query"]
        assert old["passed"] == new["passed"]
        assert old["results"] == [
            {key: hit[key] for key in old["results"][0]} for hit in new["results"]
        ], old["id"]
    selected = json.loads(
        command(
            "query-installed-selector",
            [
                args.cli,
                "knowledge",
                "query",
                SPEC,
                "--vector-json",
                str(args.query_vectors.resolve() / "first-run-key-vector.json"),
                "--top-k",
                "5",
                "--include-text",
                "--include-metadata",
                "--json",
            ],
        ).stdout
    )
    assert selected["results"] == next(
        row["results"] for row in actual["checks"] if row["id"] == "first-run-key"
    )
    release = lock["packages"]["knowledge:" + SPEC]
    receipt = {
        "verified_at": datetime.now(timezone.utc).isoformat(),
        "package": SPEC,
        "cli": command("cli-version", [args.cli, "--version"]).stdout.strip(),
        "clean_workspace": True,
        "required_signature_and_attestation": True,
        "frozen_replay": "passed",
        "lock_release": release,
        "candidate_archive_sha256": summary["artifact_sha256"],
        "published_archive_matches_candidate": release["integrity"].removeprefix(
            "sha256:"
        )
        == summary["artifact_sha256"],
        "installed_files_sha256": expected,
        "all_candidate_files_match": True,
        "build": inspection["build"],
        "edition_digest": provenance["edition_digest"],
        "complete_source_bundle_verified": True,
        "source_count": len(provenance["sources"]),
        "queries": len(actual["checks"]),
        "direct_expectations_met": sum(row["passed"] for row in actual["checks"]),
        "known_query_limitations": [
            row["id"] for row in actual["checks"] if not row["passed"]
        ],
        "all_query_results_match_tested_candidate": True,
        "installed_selector_inspect_and_query": "passed",
    }
    (ROOT / "verification/published-release.json").write_text(
        json.dumps(receipt, indent=2) + "\n"
    )
    summary["published"] = True
    summary["post_publication_clean_install"] = "passed"
    summary["published_artifact_sha256"] = release["integrity"].removeprefix("sha256:")
    summary["published_release_receipt"] = "published-release.json"
    (ROOT / "verification/summary.json").write_text(
        json.dumps(summary, indent=2) + "\n"
    )
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
