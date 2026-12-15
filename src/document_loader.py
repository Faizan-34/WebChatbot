from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document

from src import config


def load_documents(web_path: str = config.WEB_PATH) -> list[Document]:
    """Fetch a web page and return its content as LangChain documents."""
    loader = WebBaseLoader(web_path)
    return loader.load()
