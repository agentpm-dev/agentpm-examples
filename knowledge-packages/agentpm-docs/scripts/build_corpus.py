#!/usr/bin/env python3
"""Build deterministic, heading-cited chunks from verified frozen sources."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_VERSION = "0.1.2"
BUILDER_VERSION = "2026-12-22"
CHUNK_SIZE = 1600
CHUNK_OVERLAP = 150
CHUNKING_STRATEGY = "markdown-it-headings-plus-recursive-character"
PARSER = MarkdownIt("commonmark").enable("table")
SPLITTER = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n\n", "\n", " ", ""],
)


def sha(payload):
    return hashlib.sha256(payload).hexdigest()


def checked_source(root, source):
    path = (root / source["normalized_path"]).resolve()
    if not path.is_relative_to((root / "knowledge").resolve()) or not path.is_file():
        raise ValueError("Unsafe or missing frozen source")
    payload = path.read_bytes()
    if sha(payload) != source["normalized_sha256"]:
        raise ValueError(
            "Frozen source content changed; refreeze and reverify before embedding"
        )
    if not source.get("revision") or not (
        source.get("license") or source.get("redistribution_basis")
    ):
        raise ValueError("Missing source revision or redistribution basis")
    return payload.decode()


def sections(markdown, explicit=None):
    lines = markdown.splitlines(keepends=True)
    boundaries = [(0, "", [])]
    counts, hierarchy = {}, []
    authored = list(explicit or [])
    cursor = 0
    for token_index, token in enumerate(tokens := PARSER.parse(markdown)):
        if token.type != "heading_open":
            continue
        inline = tokens[token_index + 1]
        title = "".join(
            t.content
            for t in inline.children or []
            if t.type in ("text", "code_inline")
        )
        level = int(token.tag[1:])
        # The compiler supplies canonical IDs (including duplicates and explicit IDs).
        # Match in order; heading text may contain emphasis absent from plain inline text.
        anchor = None
        for i in range(cursor, len(authored)):
            candidate = authored[i]
            children = PARSER.parseInline(candidate["text"])[0].children or []
            normalized = "".join(
                t.content for t in children if t.type in ("text", "code_inline")
            )
            if candidate["level"] == level and normalized == title:
                if i != cursor:
                    raise ValueError("Compiler heading index has an unrendered entry")
                anchor = candidate["id"]
                cursor = i + 1
                break
        if anchor is None:
            if authored:
                raise ValueError(f"Heading missing from compiler index: {title}")
            base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
            number = counts.get(base, 0)
            counts[base] = number + 1
            anchor = base + ("-" + str(number) if number else "")
        while hierarchy and hierarchy[-1][0] >= level:
            hierarchy.pop()
        hierarchy.append((level, title))
        boundaries.append((token.map[0], anchor, [h[1] for h in hierarchy]))
    if authored and cursor != len(authored):
        raise ValueError("Compiler heading index has trailing unrendered entries")
    boundaries.append((len(lines), "", []))
    for (start, anchor, labels), (end, _, _) in zip(boundaries, boundaries[1:]):
        body = "".join(lines[start:end]).strip()
        if body:
            yield anchor, labels, body


def build(root=ROOT):
    frozen_path = root / "knowledge/provenance/frozen-sources.json"
    frozen = json.loads(frozen_path.read_bytes())
    if sha((root / "source-plan.json").read_bytes()) != frozen["source_plan_sha256"]:
        raise ValueError("Source policy changed after freeze")
    manifest = json.loads((root / "agent.json").read_bytes())
    if (
        manifest["version"] != PACKAGE_VERSION
        or frozen["package_version"] != PACKAGE_VERSION
    ):
        raise ValueError("Package/pipeline/frozen version mismatch")
    sources, chunks = [], []
    for source in frozen["sources"]:
        text = checked_source(root, source)
        intro = next(sections(text, source.get("headings")), ("", [], ""))[2]
        context = (
            source.get("description")
            or " ".join(
                part for part in intro.splitlines() if part and not part.startswith("#")
            )[:600]
        )
        metadata = {
            key: value
            for key, value in source.items()
            if key not in ["id", "title", "public_uri"]
        }
        sources.append(
            {
                "id": source["id"],
                "title": source["title"],
                "uri": source["public_uri"],
                "metadata": metadata,
            }
        )
        for anchor, headings, body in sections(text, source.get("headings")):
            prefix = "Source: " + source["title"] + "\nRole: " + source["role"] + "\n"
            if context:
                prefix += "Purpose: " + context + "\n"
            if headings:
                prefix += "Section: " + " > ".join(headings) + "\n"
            for piece in SPLITTER.split_text(body):
                content = prefix + "\n" + piece
                identity = (
                    source["id"] + ":" + sha((anchor + "\n" + content).encode())[:20]
                )
                if any(row["id"] == identity for row in chunks):
                    continue
                chunks.append(
                    {
                        "id": identity,
                        "source_id": source["id"],
                        "text": content,
                        "metadata": {
                            "heading_id": anchor,
                            "headings": headings,
                            "citation_uri": source.get("citation_targets", {}).get(
                                anchor
                            )
                            or source["public_uri"]
                            + (
                                "#" + anchor
                                if anchor and source.get("citation_fragments", True)
                                else ""
                            ),
                            "role": source["role"],
                            "revision": source["revision"],
                            "source_path": source["normalized_path"],
                        },
                    }
                )
    for name, rows in [("sources.jsonl", sources), ("chunks.jsonl", chunks)]:
        (root / "knowledge" / name).write_text(
            "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
        )
    provenance = {
        "package": "@zack/agentpm-docs",
        "version": PACKAGE_VERSION,
        "builder": {
            "name": "agentpm-examples-agentpm-docs-pipeline",
            "version": BUILDER_VERSION,
        },
        "frozen_sources_sha256": sha(frozen_path.read_bytes()),
        "edition_digest": frozen["edition_digest"],
        "chunking": {
            "strategy": CHUNKING_STRATEGY,
            "chunk_size": CHUNK_SIZE,
            "overlap": CHUNK_OVERLAP,
        },
        "source_count": len(sources),
        "chunk_count": len(chunks),
        "sources_sha256": sha((root / "knowledge/sources.jsonl").read_bytes()),
        "chunks_sha256": sha((root / "knowledge/chunks.jsonl").read_bytes()),
        "authority": frozen["authority"],
        "sources": frozen["sources"],
    }
    # Knowledge archives collect declared files only. Carry complete source
    # snapshots in the declared provenance JSON instead of claiming that the
    # working-tree Markdown directories are installed by the CLI.
    paths = {"source-plan.json", "knowledge/provenance/frozen-sources.json", "LICENSE"}
    for source in frozen["sources"]:
        paths.add(source["normalized_path"])
        if source.get("original_path"):
            paths.add(source["original_path"])
    paths.update(
        str(path.relative_to(root))
        for path in (root / "LICENSES").glob("*")
        if path.is_file()
    )
    provenance["source_bundle"] = {
        path: {
            "sha256": sha((root / path).read_bytes()),
            "utf8": (root / path).read_text(),
        }
        for path in sorted(paths)
    }
    provenance["builder"]["script_sha256"] = sha(Path(__file__).read_bytes())
    receipt_path = root / "knowledge/provenance/embedding-receipt.json"
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_bytes())
        vectors = root / "knowledge/embeddings/default.f32"
        if (
            receipt["chunks_sha256"] == provenance["chunks_sha256"]
            and vectors.is_file()
            and receipt["vectors_sha256"] == sha(vectors.read_bytes())
        ):
            provenance["embedding_provenance"] = receipt
    (root / "knowledge/provenance/sources-manifest.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n"
    )
    print(f"Built {len(sources)} sources and {len(chunks)} heading-cited chunks")
    return provenance


if __name__ == "__main__":
    build()
