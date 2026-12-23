"""Run real CLI retrieval examples and retain hits, citations, misses and commands."""

import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path

from openai_embeddings import DEFAULT_MODEL, request_embeddings, require_api_key

ROOT = Path(__file__).resolve().parents[1]


def run(target, cli, output, vectors=None):
    probes = json.loads((ROOT / "query-examples.json").read_bytes())
    output.mkdir(parents=True, exist_ok=True)
    usage = {}
    if vectors is None:
        vectors = request_embeddings(
            [probe["query"] for probe in probes],
            DEFAULT_MODEL,
            require_api_key(),
            usage=usage,
        )
    results = []
    for probe, vector in zip(probes, vectors, strict=True):
        vector_path = output / (probe["id"] + "-vector.json")
        vector_path.write_text(
            json.dumps(
                {
                    "vector": vector,
                    "provider": "openai",
                    "model": DEFAULT_MODEL,
                    "dimensions": len(vector),
                    "query_sha256": hashlib.sha256(probe["query"].encode()).hexdigest(),
                }
            )
            + "\n"
        )
        command = [
            cli,
            "knowledge",
            "query",
            str(target),
            "--vector-json",
            str(vector_path),
            "--top-k",
            "5",
            "--include-text",
            "--include-metadata",
            "--json",
        ]
        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            env={**os.environ, "AGENTPM_TELEMETRY": "0"},
            timeout=90,
        )
        if process.returncode:
            raise RuntimeError(f"Query {probe['id']} failed: {process.stderr}")
        value = json.loads(process.stdout)
        hits = value["results"]
        selected = [hit for hit in hits if hit["source_id"] in probe["sources"]]
        relevant = "\n".join(hit["text"] or "" for hit in selected).lower()
        missing = [term for term in probe["terms"] if term.lower() not in relevant]
        passed = bool(selected) and not missing
        results.append(
            {
                **probe,
                "passed": passed,
                "missing_terms": missing,
                "command": command,
                "retrieval_options": {
                    "top_k": 5,
                    "score_threshold": "manifest default 0.35; no postfilter or score override",
                },
                "results": hits,
            }
        )
        print(
            f"{probe['id']}: {'PASS' if passed else 'REVIEW'}; "
            + ", ".join(f"{hit['source_id']}={hit['score']:.3f}" for hit in hits[:3])
        )
    receipt = {
        "embedding_model": DEFAULT_MODEL,
        "embedding_usage": usage,
        "target": str(target),
        "probes_sha256": hashlib.sha256(
            (ROOT / "query-examples.json").read_bytes()
        ).hexdigest(),
        "checks": results,
        "scope": "Real CLI cosine retrieval with full returned text/citations. Keyword/source assertions are regression aids; inspect semantic relevance and misses, not just nonempty neighbors.",
    }
    (output / "results.json").write_text(
        json.dumps(receipt, indent=2, ensure_ascii=False) + "\n"
    )
    return vectors, receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=ROOT)
    parser.add_argument("--cli", default="agentpm")
    parser.add_argument("--output", type=Path, default=ROOT / ".verification/queries")
    parser.add_argument(
        "--reuse-vectors",
        type=Path,
        help="Use vectors from a prior query suite without another API request",
    )
    args = parser.parse_args()
    vectors = None
    if args.reuse_vectors:
        probes = json.loads((ROOT / "query-examples.json").read_text())
        vectors = []
        for probe in probes:
            value = json.loads(
                (args.reuse_vectors / (probe["id"] + "-vector.json")).read_text()
            )
            if (
                value.get("query_sha256")
                != hashlib.sha256(probe["query"].encode()).hexdigest()
            ):
                raise ValueError("Cached query vector belongs to a different question")
            vectors.append(value["vector"])
    _, receipt = run(args.target.resolve(), args.cli, args.output.resolve(), vectors)
    raise SystemExit(0 if all(row["passed"] for row in receipt["checks"]) else 1)


if __name__ == "__main__":
    main()
