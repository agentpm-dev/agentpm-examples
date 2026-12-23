import unittest

from langchain_core.messages import AIMessage, HumanMessage

from app.main import extract_final_text


class ModelOutputTests(unittest.TestCase):
    def test_plain_model_answer_remains_text(self):
        result = {
            "messages": [
                HumanMessage(content="Summarize"),
                AIMessage(content="The summary."),
            ]
        }
        self.assertEqual(extract_final_text(result), "The summary.")

    def test_provider_content_blocks_render_only_the_answer(self):
        result = {
            "messages": [
                AIMessage(
                    content=[
                        {"type": "reasoning", "summary": []},
                        {"type": "text", "text": "The summary.", "annotations": []},
                    ]
                )
            ]
        }
        self.assertEqual(extract_final_text(result), "The summary.")


if __name__ == "__main__":
    unittest.main()
