import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "books")
CHROMA_PATH = os.path.join(BASE_DIR, "chroma_db")