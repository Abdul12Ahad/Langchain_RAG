from langchain_community.document_loaders import TextLoader
import os
from src.config import DATA_PATH

def load_documents():
    documents = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".md"):
            loader = TextLoader(
                os.path.join(DATA_PATH, file),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    return documents