from src.loader import load_documents
from src.splitter import split_documents
from src.vectordb import create_vector_store

documents = load_documents()
chunks = split_documents(documents)
create_vector_store(chunks)

print("Database built successfully!")