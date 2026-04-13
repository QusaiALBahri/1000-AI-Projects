# LegalDocAnalyzer (Advanced)

## Overview
An AI-powered legal document analysis tool that leverages Large Language Models (LLMs) and Vector Embeddings to identify high-risk clauses and perform automated legal audits on PDF contracts.

## Tech Stack
- **LLM:** GPT-4 (via OpenAI API)
- **Orchestration:** LangChain
- **Vector Store:** FAISS (Facebook AI Similarity Search)
- **PDF Parsing:** PyPDF2

## Installation
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Set your OpenAI API Key in `main.py`.

## Usage
1. Place your legal document as `contract.pdf` in the root directory.
2. Run the script: `python main.py`.
3. The system will index the document and output a risk assessment based on the query.

## AI Tutorial: Advanced Concepts
### 1. RAG (Retrieval Augmented Generation)
Standard LLMs have a knowledge cutoff. RAG allows the model to "look up" specific facts from a private document (the contract) before generating an answer, eliminating hallucinations.

### 2. Vector Embeddings & FAISS
Text is converted into high-dimensional vectors. FAISS allows us to perform a "similarity search," finding the exact paragraph in a 50-page contract that relates to "Liability" without reading the whole file every time.

### 3. Recursive Character Splitting
Legal documents have complex structures. We use `RecursiveCharacterTextSplitter` to ensure that paragraphs are not cut in half, preserving the semantic meaning of legal clauses.
