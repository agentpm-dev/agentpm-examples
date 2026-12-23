#!/usr/bin/env python3
import argparse
import array
import json
import hashlib
import math
import os
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path


DEFAULT_MODEL = "text-embedding-3-small"
DIMENSIONS = 1536
EMBEDDINGS_URL = "https://api.openai.com/v1/embeddings"

try:
    import certifi  # type: ignore
except ImportError:
    certifi = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate OpenAI embeddings for the agentpm-docs Knowledge package."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    chunks = subparsers.add_parser(
        "chunks-to-f32",
        help="Read knowledge/chunks.jsonl and write a little-endian float32 vectors file.",
    )
    chunks.add_argument("--chunks", required=True, help="Path to chunks.jsonl")
    chunks.add_argument("--output", required=True, help="Path to write .f32 output")
    chunks.add_argument("--model", default=DEFAULT_MODEL, help="Embedding model")
    chunks.add_argument("--batch-size", type=int, default=64)
    chunks.add_argument(
        "--receipt", help="Write source/vector hashes and request usage"
    )

    query = subparsers.add_parser(
        "query-to-json",
        help="Embed a query string or input file and write query JSON for agentpm knowledge query.",
    )
    query_group = query.add_mutually_exclusive_group(required=True)
    query_group.add_argument("--text", help="Inline query text")
    query_group.add_argument(
        "--input-file", help="Path to a text file containing the query"
    )
    query.add_argument("--output", required=True, help="Path to write query JSON")
    query.add_argument("--model", default=DEFAULT_MODEL, help="Embedding model")

    adapter = subparsers.add_parser(
        "adapter",
        help="Read the AgentPM embedding adapter stdin contract and write vector JSON to stdout.",
    )
    adapter.add_argument(
        "--default-model",
        default=DEFAULT_MODEL,
        help="Fallback embedding model when stdin omits embedding.model",
    )

    return parser.parse_args()


def require_api_key() -> str:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("OPENAI_API_KEY is required")
    return api_key


def load_query_text(args: argparse.Namespace) -> str:
    if args.text is not None:
        return args.text
    return Path(args.input_file).read_text(encoding="utf-8")


def build_ssl_context() -> ssl.SSLContext:
    if certifi is not None:
        return ssl.create_default_context(cafile=certifi.where())
    return ssl.create_default_context()


def build_ssl_help_message(exc: BaseException) -> str:
    return (
        f"OpenAI embeddings request failed: {exc}\n"
        "Python could not verify the TLS certificate chain.\n"
        "Try one of these:\n"
        "1. Install certifi into the Python environment running this script: "
        "`python3 -m pip install certifi`\n"
        "2. On macOS system Python, run the bundled certificate installer if available.\n"
        "3. Use a Python environment that already has an up-to-date CA bundle."
    )


def request_embeddings(
    texts: list[str], model: str, api_key: str, *, usage: dict | None = None
) -> list[list[float]]:
    payload = json.dumps({"model": model, "input": texts}).encode("utf-8")
    request = urllib.request.Request(
        EMBEDDINGS_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        for attempt in range(4):
            try:
                with urllib.request.urlopen(
                    request, context=build_ssl_context(), timeout=90
                ) as response:
                    body = response.read().decode("utf-8")
                break
            except urllib.error.HTTPError as exc:
                if exc.code not in (429, 500, 502, 503, 504) or attempt == 3:
                    raise
                time.sleep(2**attempt)
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"OpenAI embeddings request failed: HTTP {exc.code}") from exc
    except ssl.SSLCertVerificationError as exc:
        raise SystemExit(build_ssl_help_message(exc)) from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, ssl.SSLCertVerificationError):
            raise SystemExit(build_ssl_help_message(exc.reason)) from exc
        raise SystemExit(f"OpenAI embeddings request failed: {exc.reason}") from exc

    data = json.loads(body)
    if usage is not None:
        for key, value in data.get("usage", {}).items():
            if isinstance(value, int):
                usage[key] = usage.get(key, 0) + value
    rows = data.get("data", [])
    if len(rows) != len(texts) or {row.get("index") for row in rows} != set(
        range(len(texts))
    ):
        raise ValueError(
            "Embedding response indices do not match the requested text rows"
        )
    embeddings = [
        row["embedding"] for row in sorted(rows, key=lambda row: row["index"])
    ]
    for row in embeddings:
        if len(row) != DIMENSIONS or any(
            not isinstance(x, (float, int)) or not math.isfinite(x) for x in row
        ):
            raise ValueError(
                "Embedding response has invalid dimensions or non-finite values"
            )
        norm = math.sqrt(sum(x * x for x in row))
        if norm == 0:
            raise ValueError("Embedding response has zero norm")
        row[:] = [x / norm for x in row]
    return embeddings


def write_f32(path: Path, vectors: list[list[float]]) -> None:
    values = array.array("f")
    for row in vectors:
        values.extend(row)
    if sys.byteorder != "little":
        values.byteswap()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("wb") as handle:
        values.tofile(handle)


def command_chunks_to_f32(args: argparse.Namespace) -> None:
    api_key = require_api_key()
    chunks_path = Path(args.chunks)
    texts: list[str] = []
    with chunks_path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            record = json.loads(stripped)
            text = record.get("text")
            if not isinstance(text, str) or not text.strip():
                raise SystemExit(
                    f'{chunks_path}:{line_number} is missing a non-empty "text" field'
                )
            texts.append(text)

    if not texts:
        raise SystemExit(f"{chunks_path} did not contain any chunk rows")

    if not 1 <= args.batch_size <= 128:
        raise ValueError("batch-size must be between 1 and 128")
    embeddings = []
    usage = {}
    for start in range(0, len(texts), args.batch_size):
        embeddings.extend(
            request_embeddings(
                texts[start : start + args.batch_size], args.model, api_key, usage=usage
            )
        )
        print(f"Embedded {len(embeddings)}/{len(texts)} chunks", file=sys.stderr)
    path = Path(args.output)
    temporary = path.with_suffix(".pending")
    write_f32(temporary, embeddings)
    temporary.replace(path)
    if args.receipt:
        receipt = {
            "model": args.model,
            "provider": "openai",
            "dimensions": DIMENSIONS,
            "normalized": True,
            "rows": len(embeddings),
            "batch_size": args.batch_size,
            "usage": usage,
            "chunks_sha256": hashlib.sha256(chunks_path.read_bytes()).hexdigest(),
            "vectors_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "vector_format": "little-endian float32; row order matches chunks.jsonl",
        }
        Path(args.receipt).write_text(json.dumps(receipt, indent=2) + "\n")
    print(
        f"Wrote {len(embeddings)} vectors x {len(embeddings[0])} dimensions to {args.output}",
        file=sys.stderr,
    )


def command_query_to_json(args: argparse.Namespace) -> None:
    api_key = require_api_key()
    text = load_query_text(args)
    embeddings = request_embeddings([text], args.model, api_key)
    vector = embeddings[0]
    output = {
        "vector": vector,
        "provider": "openai",
        "model": args.model,
        "dimensions": len(vector),
    }
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(
        f"Wrote query vector with {len(vector)} dimensions to {args.output}",
        file=sys.stderr,
    )


def command_adapter(args: argparse.Namespace) -> None:
    api_key = require_api_key()
    payload = json.load(sys.stdin)
    text = payload.get("text")
    if not isinstance(text, str) or not text.strip():
        raise SystemExit('adapter stdin payload must include non-empty "text"')
    embedding = payload.get("embedding")
    if embedding is not None and not isinstance(embedding, dict):
        raise SystemExit(
            'adapter stdin payload "embedding" must be an object when present'
        )
    model = (
        embedding.get("model")
        if isinstance(embedding, dict) and isinstance(embedding.get("model"), str)
        else args.default_model
    )
    embeddings = request_embeddings([text], model, api_key)
    vector = embeddings[0]
    output = {
        "vector": vector,
        "provider": "openai",
        "model": model,
        "dimensions": len(vector),
    }
    json.dump(output, sys.stdout)
    sys.stdout.write("\n")


def main() -> None:
    args = parse_args()
    if args.command == "chunks-to-f32":
        command_chunks_to_f32(args)
        return
    if args.command == "query-to-json":
        command_query_to_json(args)
        return
    if args.command == "adapter":
        command_adapter(args)
        return
    raise SystemExit(f"Unsupported command: {args.command}")


if __name__ == "__main__":
    main()
