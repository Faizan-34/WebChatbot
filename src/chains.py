from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough,
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.retrievers import BaseRetriever

from src import config
from src.llm import get_llm
from src.vector_store import format_documents


def answer_question(question: str, retriever: BaseRetriever) -> str:
    """Retrieve relevant context and generate a grounded answer."""
    retrieval_chain = RunnableParallel(
        {
            "context": retriever | RunnableLambda(format_documents),
            "question": RunnablePassthrough(),
        }
    )
    llm = get_llm()
    rag_chain = retrieval_chain | config.SYSTEM_PROMPT | llm | StrOutputParser()
    return rag_chain.invoke(question)
