from langchain_chroma import Chroma
from src.embeddings import get_embeddings
from src.config import CHROMA_PATH


def create_vector_store(chunks):
    embeddings = get_embeddings()

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )

    return db


def load_vector_store():
    embeddings = get_embeddings()

    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    return db