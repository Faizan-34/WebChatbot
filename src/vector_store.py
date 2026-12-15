from collections.abc import Sequence

from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever

from src import config
from src.embeddings import get_embeddings_model


def build_vector_store(chunks: Sequence[Document]) -> Chroma:
    """Embed document chunks and build an in-memory Chroma index."""
    embedding_model = get_embeddings_model()
    return Chroma.from_documents(documents=list(chunks), embedding=embedding_model)


def get_retriever(
    vector_store: Chroma, k: int = config.TOP_K_RESULTS
) -> BaseRetriever:
    """Create a retriever that returns the top-k matching chunks."""
    return vector_store.as_retriever(search_kwargs={"k": k})


def format_documents(documents: Sequence[Document]) -> str:
    """Join retrieved document contents into a single context string."""
    return "\n\n".join(document.page_content for document in documents)
