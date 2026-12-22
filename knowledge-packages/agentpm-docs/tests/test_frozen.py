"""Contract checks for the committed source bundle; no private repositories needed."""

import hashlib
import array
import math
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_corpus


class FrozenSourcesTests(unittest.TestCase):
    def test_complete_bundle_and_original_normative_bytes(self):
        frozen = json.loads(
            (ROOT / "knowledge/provenance/frozen-sources.json").read_bytes()
        )
        docs = [s for s in frozen["sources"] if s.get("edition") == "v0.2"]
        self.assertEqual(len(docs), 85)
        self.assertEqual(len(frozen["sources"]), 98)
        self.assertEqual(len({s["id"] for s in frozen["sources"]}), 98)
        self.assertEqual(
            len([s for s in frozen["sources"] if s["role"] == "tested-example"]), 5
        )
        for source in frozen["sources"]:
            with self.subTest(source=source["id"]):
                text = build_corpus.checked_source(ROOT, source)
                self.assertTrue(text.strip())
                self.assertNotIn("<FirstRunAgent", text)
                self.assertNotIn("<FirstRunTemplate", text)
                self.assertNotIn("source-docs/v0.1", source["normalized_path"])
                if source.get("edition") == "v0.2":
                    self.assertTrue(source["source_path"].endswith((".mdx", ".json")))
                    self.assertEqual(source["source_sha256"], source["authored_sha256"])
                    self.assertEqual(
                        source["normalized_sha256"], source["compiled_markdown_sha256"]
                    )
                if source.get("original_path"):
                    self.assertEqual(
                        hashlib.sha256(
                            (ROOT / source["original_path"]).read_bytes()
                        ).hexdigest(),
                        source["source_sha256"],
                    )
                if source.get("source_format") == "structured-recipe":
                    self.assertIn("agentpm", text)
                    self.assertIn("Next steps", text)
                    self.assertIsNotNone(source["recipe_provenance"])

    def test_all_chunks_have_real_source_and_valid_heading_citations(self):
        sources = {
            row["id"]: row
            for row in map(
                json.loads, (ROOT / "knowledge/sources.jsonl").read_text().splitlines()
            )
        }
        chunks = list(
            map(json.loads, (ROOT / "knowledge/chunks.jsonl").read_text().splitlines())
        )
        self.assertEqual(len({row["id"] for row in chunks}), len(chunks))
        for row in chunks:
            source = sources[row["source_id"]]
            metadata = row["metadata"]
            self.assertTrue(
                metadata["citation_uri"].startswith(source["uri"])
                or metadata["citation_uri"]
                in source["metadata"].get("citation_targets", {}).values()
            )
            if source["metadata"].get("headings") and metadata["heading_id"]:
                self.assertIn(
                    metadata["heading_id"],
                    [h["id"] for h in source["metadata"]["headings"]],
                )

    def test_declared_provenance_carries_all_original_and_normalized_sources(self):
        data = json.loads(
            (ROOT / "knowledge/provenance/sources-manifest.json").read_bytes()
        )
        bundle = data["source_bundle"]
        for source in data["sources"]:
            self.assertEqual(
                bundle[source["normalized_path"]]["sha256"], source["normalized_sha256"]
            )
            if source.get("original_path"):
                self.assertEqual(
                    bundle[source["original_path"]]["sha256"], source["source_sha256"]
                )
        for record in bundle.values():
            self.assertEqual(
                hashlib.sha256(record["utf8"].encode()).hexdigest(), record["sha256"]
            )

    def test_embedding_rows_are_current_finite_normalized_and_ordered(self):
        receipt = json.loads(
            (ROOT / "knowledge/provenance/embedding-receipt.json").read_bytes()
        )
        vectors = (ROOT / "knowledge/embeddings/default.f32").read_bytes()
        self.assertEqual(hashlib.sha256(vectors).hexdigest(), receipt["vectors_sha256"])
        self.assertEqual(
            hashlib.sha256((ROOT / "knowledge/chunks.jsonl").read_bytes()).hexdigest(),
            receipt["chunks_sha256"],
        )
        self.assertEqual(len(vectors), receipt["rows"] * receipt["dimensions"] * 4)
        values = array.array("f")
        values.frombytes(vectors)
        if sys.byteorder != "little":
            values.byteswap()
        self.assertTrue(all(math.isfinite(value) for value in values))
        for i in range(0, len(values), receipt["dimensions"]):
            self.assertAlmostEqual(
                sum(v * v for v in values[i : i + receipt["dimensions"]]), 1.0, places=5
            )


if __name__ == "__main__":
    unittest.main()
