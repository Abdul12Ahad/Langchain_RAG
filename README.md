LangChain RAG System (Groq + Chroma)
Overview

This project implements a Retrieval-Augmented Generation (RAG) system using LangChain, HuggingFace embeddings, Chroma vector database, and Groq’s LLaMA 3.1 model.

It retrieves relevant document chunks for a query and generates grounded answers using an LLM.

Tech Stack

Python

LangChain

Groq (llama-3.1-8b-instant)

HuggingFace Sentence Transformers

ChromaDB

How It Works

Load documents

Split into overlapping chunks

Generate embeddings

Store in Chroma vector DB

Retrieve relevant chunks (MMR search)

Generate context-grounded answer using Groq

Setup

Install dependencies:

pip install langchain langchain-groq chromadb sentence-transformers python-dotenv

Add a .env file:

GROQ_API_KEY=your_api_key_here

Build the vector database:

python build_db.py

Run a query:

python -m scripts.query "Your question here"

Key Features

Persistent vector database

Max Marginal Relevance retrieval

Strict context-grounded prompting

Debug view of retrieved chunks

Fast inference using Groq

What This Project Demonstrates

End-to-end RAG architecture

Embedding + Vector Search workflow

Retrieval debugging

LLM grounding techniques