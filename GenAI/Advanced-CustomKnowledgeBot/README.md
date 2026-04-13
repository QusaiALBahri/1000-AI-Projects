# CustomKnowledgeBot (Advanced)

## Overview
A Retrieval-Augmented Generation (RAG) bot that allows users to upload their own knowledge base (text files, PDFs, or raw strings) and ask questions based specifically on that data.

## Tech Stack
- **LLM:** OpenAI GPT-4
- **Vector Database:** FAISS
- **Framework:** LangChain
- **Embeddings:** OpenAI `text-embedding-3-small`

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to `main.py`.
3. Run: `python main.py`

## Usage
1. Call `ingest_data()` with a list of strings containing your knowledge.
2. Call `ask()` with a natural language question.

## AI Tutorial: Advanced Concepts
### 1. RAG (Retrieval Augmented Generation)
RAG solves the "hallucination" problem. Instead of relying on the LLM's internal weights, the bot:
1. Converts the user query into a vector.
2. Finds the most similar chunks of text in the FAISS database.
3. Passes those chunks as "Context" to the LLM.

### 2. Vector Space & Cosine Similarity
Embeddings convert text into a list of numbers (vectors). When we search, the system calculates the cosine similarity between the query vector and the document vectors. The closest vectors are the most semantically relevant.

### 3. Chunking Strategy
Large documents cannot fit into an LLM's context window. We use `RecursiveCharacterTextSplitter` to break text into manageable pieces while ensuring that sentences aren't cut off mid-way.
