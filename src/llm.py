from langchain_groq import ChatGroq

from src import config


def get_llm():
    """Create the configured Groq chat model."""
    return ChatGroq(model=config.LLM_MODEL_NAME, temperature=0)
