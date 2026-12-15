from src import config
from src.chains import answer_question
from src.document_loader import load_documents
from src.splitter import split_documents
from src.vector_store import build_vector_store, get_retriever


def run_chatbot(question: str, web_path: str = config.WEB_PATH) -> str:
    """Fetch the source page, build a retriever, and answer a question."""
    config.check_api_keys()
    documents = load_documents(web_path)
    chunks = split_documents(documents)
    vector_store = build_vector_store(chunks)
    retriever = get_retriever(vector_store)
    return answer_question(question, retriever)
