from src.vectordb import load_vector_store
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def ask_question(query):
    db = load_vector_store()

    results = results = db.similarity_search(query, k=2)

    print("\n\n===== RETRIEVED DOCUMENTS =====\n")
    for i, doc in enumerate(results):
        print(f"\n--- Chunk {i+1} ---")
        print(doc.page_content)

    context = "\n\n".join([doc.page_content for doc in results])

    final_prompt = f"""
You are a strict extractive QA system.

Answer the question ONLY using exact information from the context.
Base your answer on the most directly relevant passage.
Do not infer beyond the text.

Context:
{context}

Question:
{query}

Provide a concise answer based strictly on the text.
"""

    model = ChatGroq(
        model="llama-3.1-8b-instant"
    )

    response = model.invoke(final_prompt)

    return response.content