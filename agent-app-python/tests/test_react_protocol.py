"""Exercise the legacy text protocol without network, credentials or installs."""

import contextlib
import importlib
import io
import sys
import unittest
from unittest.mock import patch

from langchain_core.language_models.fake_chat_models import FakeListChatModel


class NoStopModel(FakeListChatModel):
    def _call(self, messages, stop=None, run_manager=None, **kwargs):
        if stop is not None:
            raise AssertionError("Luna must not receive ReAct stop sequences")
        return super()._call(messages, stop=stop, run_manager=run_manager, **kwargs)


class ReactProtocolTests(unittest.TestCase):
    def test_format_repair_executes_tool_and_reaches_final_answer(self):
        calls = []

        def load(spec, **_kwargs):
            name = spec.split("/")[1].split("@")[0]

            def invoke(value):
                calls.append((name, value))
                return {"ok": True, "summary": "Refresh restores search results."}

            return {
                "meta": {
                    "name": name,
                    "description": "A local test Tool.",
                    "inputs": {"type": "object"},
                    "outputs": {"type": "object"},
                },
                "func": invoke,
            }

        model = NoStopModel(
            responses=[
                "I should summarize this note.",
                "Thought: Summarize the note.\nAction: summarize-text\n"
                'Action Input: {"text": "Search results disappear."}',
                "Thought: I have the answer\nFinal Answer: Refresh restores search results.",
            ]
        )
        sys.modules.pop("app.main", None)
        try:
            with (
                patch("agentpm.load", side_effect=load),
                patch("langchain_openai.ChatOpenAI", return_value=model),
                contextlib.redirect_stdout(io.StringIO()),
            ):
                app = importlib.import_module("app.main")
                result = app.executor.invoke({"input": "Summarize the supplied note."})
            self.assertEqual(result["output"], "Refresh restores search results.")
            self.assertEqual(
                calls, [("summarize-text", {"text": "Search results disappear."})]
            )
        finally:
            sys.modules.pop("app.main", None)


if __name__ == "__main__":
    unittest.main()
