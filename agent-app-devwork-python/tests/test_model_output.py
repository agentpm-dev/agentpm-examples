import unittest

from langchain_core.messages import AIMessage

from app.main import extract_assistant_text


class ModelOutputTests(unittest.TestCase):
    def test_new_plain_answer_excludes_prior_messages(self):
        messages = [
            AIMessage(content="Earlier answer"),
            AIMessage(content="The summary."),
        ]
        self.assertEqual(extract_assistant_text(messages, 1), "The summary.")

    def test_provider_content_blocks_render_only_the_answer(self):
        messages = [
            AIMessage(
                content=[
                    {"type": "reasoning", "summary": []},
                    {"type": "text", "text": "The summary.", "annotations": []},
                ]
            )
        ]
        self.assertEqual(extract_assistant_text(messages, 0), "The summary.")


if __name__ == "__main__":
    unittest.main()
