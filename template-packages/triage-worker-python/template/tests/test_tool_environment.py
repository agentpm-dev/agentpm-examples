import contextlib
import io
import unittest
from unittest.mock import patch

from app.tooling import _load_configured_tool


class ToolEnvironmentTests(unittest.TestCase):
    def test_missing_required_environment_omits_tool_with_actionable_message(self):
        message = "Missing environment variable: SLACK_BOT_TOKEN. SLACK_BOT_TOKEN is required and has no default value."
        output = io.StringIO()
        with patch("app.tooling.load", side_effect=ValueError(message)):
            with contextlib.redirect_stderr(output):
                self.assertIsNone(
                    _load_configured_tool("@zack/slack-post-message@0.1.3", {})
                )
        self.assertIn("@zack/slack-post-message@0.1.3", output.getvalue())
        self.assertIn("SLACK_BOT_TOKEN", output.getvalue())

    def test_configured_tool_uses_normal_sdk_validation(self):
        loaded = {"meta": {"name": "slack-post-message"}, "func": object()}
        environment = {"SLACK_BOT_TOKEN": "fixture-not-used"}
        with patch("app.tooling.load", return_value=loaded) as load:
            self.assertIs(
                _load_configured_tool("@zack/slack-post-message@0.1.3", environment),
                loaded,
            )
        load.assert_called_once_with(
            "@zack/slack-post-message@0.1.3", with_meta=True, env=environment
        )

    def test_other_loading_errors_remain_fatal(self):
        with patch("app.tooling.load", side_effect=ValueError("Invalid manifest")):
            with self.assertRaisesRegex(ValueError, "Invalid manifest"):
                _load_configured_tool("@zack/slack-post-message@0.1.3", {})


if __name__ == "__main__":
    unittest.main()
