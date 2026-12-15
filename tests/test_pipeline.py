import unittest
from unittest.mock import patch

from src import pipeline


class RunChatbotTests(unittest.TestCase):
    @patch(
        "src.pipeline.answer_question",
        return_value="An options chain lists contracts.",
    )
    @patch("src.pipeline.get_retriever", return_value="retriever")
    @patch("src.pipeline.build_vector_store", return_value="vector store")
    @patch("src.pipeline.split_documents", return_value=["chunk"])
    @patch("src.pipeline.load_documents", return_value=["document"])
    @patch("src.pipeline.config.check_api_keys")
    def test_runs_pipeline_and_returns_answer(
        self,
        check_api_keys,
        load_documents,
        split_documents,
        build_vector_store,
        get_retriever,
        answer_question,
    ):
        result = pipeline.run_chatbot(
            "What is an options chain?", "https://example.com"
        )

        self.assertEqual(result, "An options chain lists contracts.")
        check_api_keys.assert_called_once_with()
        load_documents.assert_called_once_with("https://example.com")
        split_documents.assert_called_once_with(["document"])
        build_vector_store.assert_called_once_with(["chunk"])
        get_retriever.assert_called_once_with("vector store")
        answer_question.assert_called_once_with(
            "What is an options chain?", "retriever"
        )


if __name__ == "__main__":
    unittest.main()
