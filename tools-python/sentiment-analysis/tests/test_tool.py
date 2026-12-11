from __future__ import annotations

import io
import json
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from sentiment_analysis import ToolError, analyze
from sentiment_analysis.__main__ import main

ROOT = Path(__file__).resolve().parents[1]


class SentimentTests(unittest.TestCase):
    def test_real_vader_positive_negative_and_neutral(self) -> None:
        for text, label in [
            ("This is wonderful and I love it!", "positive"),
            ("This is terrible and I hate it!", "negative"),
            ("The box is on the table.", "neutral"),
        ]:
            with self.subTest(text=text):
                result = analyze(text)
                self.assertEqual(result["label"], label)
                self.assertEqual(
                    set(result["scores"]), {"neg", "neu", "pos", "compound"}
                )

    def test_existing_compound_thresholds_are_preserved(self) -> None:
        for compound, label in [
            (0.051, "positive"),
            (0.05, "neutral"),
            (-0.05, "neutral"),
            (-0.051, "negative"),
        ]:
            with self.subTest(compound=compound), patch(
                "sentiment_analysis._analyzer"
            ) as scorer:
                scorer.polarity_scores.return_value = {
                    "neg": 0,
                    "neu": 1,
                    "pos": 0,
                    "compound": compound,
                }
                self.assertEqual(analyze("threshold fixture")["label"], label)

    def test_module_accepts_stdin_and_emits_one_json_result(self) -> None:
        result = subprocess.run(
            [sys.executable, "-u", "-m", "sentiment_analysis"],
            input=json.dumps({"text": "I love this!"}),
            text=True,
            capture_output=True,
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stderr, "")
        output = json.loads(result.stdout)
        self.assertTrue(output["ok"])
        self.assertEqual(output["label"], "positive")
        self.assertEqual(set(output), {"ok", "label", "scores"})

    def test_unexpected_input_keeps_error_envelope_and_exit_one(self) -> None:
        result = subprocess.run(
            [sys.executable, "-u", "-m", "sentiment_analysis"],
            input="{}",
            text=True,
            capture_output=True,
            cwd=ROOT,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        output = json.loads(result.stdout)
        self.assertFalse(output["ok"])
        self.assertEqual(output["error"]["code"], "UNEXPECTED")

    def test_tool_error_keeps_details_and_value_error_exit_zero(self) -> None:
        output = io.StringIO()
        with patch(
            "sentiment_analysis.__main__.sys.stdin", io.StringIO('{"text":"fixture"}')
        ), patch(
            "sentiment_analysis.__main__.analyze",
            side_effect=ToolError("FIXTURE", "fixture error", {"field": "text"}),
        ), redirect_stdout(
            output
        ), self.assertRaises(
            SystemExit
        ) as error:
            main()
        self.assertEqual(error.exception.code, 0)
        self.assertEqual(
            json.loads(output.getvalue()),
            {
                "ok": False,
                "error": {
                    "code": "FIXTURE",
                    "message": "fixture error",
                    "details": {"field": "text"},
                },
            },
        )


if __name__ == "__main__":
    unittest.main()
