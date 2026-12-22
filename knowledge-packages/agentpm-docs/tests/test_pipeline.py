import array
import contextlib
import copy
import io
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_corpus as corpus
import freeze_sources as freeze
import openai_embeddings as embeddings


class SourceTests(unittest.TestCase):
    def test_fences_are_not_headings_and_duplicate_titles_keep_compiler_ids(self):
        text = "# Intro\n\n## Example\n```python\n# not a heading\n```\n\n## Example\nSecond\n"
        headings = [
            {"text": "Intro", "level": 1, "id": "intro"},
            {"text": "Example", "level": 2, "id": "example"},
            {"text": "Example", "level": 2, "id": "example-2"},
        ]
        parts = list(corpus.sections(text, headings))
        self.assertEqual([part[0] for part in parts], ["intro", "example", "example-2"])
        self.assertIn("# not a heading", parts[1][2])

    def test_inline_code_underscores_are_part_of_the_heading(self):
        parts = list(
            corpus.sections(
                "## Set `OPENAI_API_KEY`\ntext",
                [{"text": "Set OPENAI_API_KEY", "level": 2, "id": "credential"}],
            )
        )
        self.assertEqual(parts[0][0], "credential")

    def test_extra_heading_index_entry_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "trailing"):
            list(
                corpus.sections(
                    "# Intro\n",
                    [
                        {"text": "Intro", "level": 1, "id": "intro"},
                        {"text": "Missing", "level": 2, "id": "missing"},
                    ],
                )
            )

    def test_source_drift_and_outside_paths_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "knowledge").mkdir()
            path = root / "knowledge/source.md"
            path.write_text("approved\n")
            record = {
                "normalized_path": "knowledge/source.md",
                "normalized_sha256": corpus.sha(path.read_bytes()),
                "revision": "a" * 40,
                "license": "MIT",
            }
            self.assertEqual(corpus.checked_source(root, record), "approved\n")
            path.write_text("changed\n")
            with self.assertRaisesRegex(ValueError, "changed"):
                corpus.checked_source(root, record)
            record["normalized_path"] = "../outside.md"
            with self.assertRaisesRegex(ValueError, "Unsafe"):
                corpus.checked_source(root, record)

    def test_explainer_keeps_definitions_and_links_but_omits_selector_state(self):
        html = '<h1>Agent Package Management</h1><aside>sidebar</aside><p>No curated public example is currently available. <a href="/explore">Browse</a></p><h2 id="execution">Execution</h2><p>Installing does not execute an agent. <a href="/docs/v0.2/run/harness">Harness</a></p><svg><text>icon</text></svg><pre><code>agentpm init</code></pre>'
        text = freeze.static_explainer(html)
        self.assertIn("Installing does not execute", text)
        self.assertIn("https://agentpackagemanager.com/docs/v0.2/run/harness", text)
        self.assertIn("agentpm init", text)
        self.assertNotIn("sidebar", text)
        self.assertNotIn("curated", text)
        self.assertNotIn("icon", text)

    def test_pinned_paths_cannot_escape_or_use_mutable_branches(self):
        for revision, path in [
            ("main", "README.md"),
            ("a" * 40, "../secret"),
            ("a" * 40, "/absolute"),
        ]:
            with (
                self.subTest(revision=revision, path=path),
                self.assertRaises(ValueError),
            ):
                freeze.pinned(Path("."), revision, path)

    def test_explainer_accessibility_copy_does_not_duplicate_visible_facts(self):
        text = freeze.static_explainer(
            '<ul><li><span>Git</span><span class="sr-only">Git: Version source.</span>'
            '<span aria-hidden="true">Version source.</span></li></ul>'
        )
        self.assertEqual(text.count("Version source."), 1)

    def test_explainer_citations_use_actual_html_ids(self):
        headings = freeze.explainer_headings(
            '<h1>Intro</h1><section id="execution"><h2 id="execution-heading">Who runs it?</h2><h3>Details</h3></section>'
        )
        self.assertEqual(
            [h["id"] for h in headings], ["", "execution-heading", "execution"]
        )


class EmbeddingTests(unittest.TestCase):
    def request(self, rows, count=2):
        response = {"data": rows, "usage": {"total_tokens": 3}}
        with (
            patch.object(embeddings, "build_ssl_context", return_value=None),
            patch.object(
                embeddings.urllib.request,
                "urlopen",
                return_value=io.BytesIO(json.dumps(response).encode()),
            ),
        ):
            usage = {}
            result = embeddings.request_embeddings(
                ["text"] * count, embeddings.DEFAULT_MODEL, "test-key", usage=usage
            )
            self.assertEqual(usage["total_tokens"], 3)
            return result

    def test_response_order_follows_indices_not_response_array_order(self):
        a = [1.0] + [0.0] * (embeddings.DIMENSIONS - 1)
        b = [0.0, 2.0] + [0.0] * (embeddings.DIMENSIONS - 2)
        result = self.request(
            [{"index": 1, "embedding": b}, {"index": 0, "embedding": a}]
        )
        self.assertEqual(result[0][0], 1)
        self.assertEqual(result[1][1], 1)

    def test_missing_duplicate_nonfinite_and_wrong_dimension_rows_fail(self):
        valid = [1.0] + [0.0] * (embeddings.DIMENSIONS - 1)
        rows = [{"index": 0, "embedding": valid}, {"index": 1, "embedding": valid}]
        changes = [
            rows[:1],
            [rows[0], rows[0]],
            [rows[0], {"index": 1, "embedding": [1.0]}],
            [
                rows[0],
                {"index": 1, "embedding": [float("nan")] * embeddings.DIMENSIONS},
            ],
        ]
        for bad in changes:
            with self.subTest(rows=len(bad)), self.assertRaises(ValueError):
                self.request(bad)

    def test_vector_file_has_exact_little_endian_float32_layout(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "test.f32"
            embeddings.write_f32(path, [[1.0, -0.5], [0.25, 0.0]])
            self.assertEqual(path.read_bytes(), struct.pack("<4f", 1, -0.5, 0.25, 0))


if __name__ == "__main__":
    unittest.main()
