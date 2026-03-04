import sys
from dotenv import load_dotenv
from src.rag_chain import ask_question

load_dotenv()

query = sys.argv[1]
answer = ask_question(query)

print(answer)