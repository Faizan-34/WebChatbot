import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
os.environ.setdefault("USER_AGENT", "WebChatbot/0.1.0")

WEB_PATH = "https://gocharting.com/docs/options-desk/option-chain"
LLM_MODEL_NAME = "openai/gpt-oss-20b"
EMBEDDING_MODEL_NAME = "jina-embeddings-v2-base-en"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K_RESULTS = 3

SYSTEM_PROMPT = PromptTemplate(
    template="""
You are a helpful assistant. Answer the question using only the supplied context.
If the context does not contain the answer, say that you do not know.

Context:
{context}

Question:
{question}
""",
    input_variables=["question", "context"],
)


def check_api_keys() -> None:
    """Raise a clear error when a required provider key is unavailable."""
    missing = [
        name
        for name in ("GROQ_API_KEY", "JINA_API_KEY")
        if not os.getenv(name)
    ]
    if missing:
        names = ", ".join(missing)
        raise ValueError(
            f"Missing required environment variable(s): {names}. "
            "Set them in a local .env file or your environment."
        )
