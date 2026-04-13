import os
from typing import List, Dict
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from PyPDF2 import PdfReader

class LegalDocAnalyzer:
    def __init__(self, api_key: str):
        os.environ["OPENAI_API_KEY"] = api_key
        self.llm = ChatOpenAI(model="gpt-4-turbo-preview", temperature=0)
        self.embeddings = OpenAIEmbeddings()
        self.text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)

    def _extract_text(self, pdf_path: str) -> str:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

    def process_document(self, pdf_path: str):
        """Processes PDF and creates a searchable vector index."""
        text = self._extract_text(pdf_path)
        chunks = self.text_splitter.split_text(text)
        vector_store = FAISS.from_texts(chunks, self.embeddings)
        return vector_store

    def analyze_risk(self, vector_store, query: str) -> str:
        """Performs risk analysis based on specific legal queries."""
        template = """
        You are an expert legal analyst. Analyze the following document excerpts and identify 
        potential risks, missing clauses, or unfavorable terms.
        
        Context: {context}
        Question: {question}
        
        Provide a structured response with:
        1. Risk Level (Low/Medium/High)
        2. Identified Clause/Issue
        3. Recommended Mitigation
        """
        prompt = PromptTemplate(template=template, input_variables=["context", "question"])
        chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=vector_store.as_retriever(),
            chain_type_kwargs={"prompt": prompt}
        )
        return chain.invoke(query)["result"]

if __name__ == "__main__":
    # Usage Example
    API_KEY = "your-openai-api-key"
    analyzer = LegalDocAnalyzer(API_KEY)
    
    # Path to a legal contract PDF
    doc_path = "contract.pdf" 
    if os.path.exists(doc_path):
        index = analyzer.process_document(doc_path)
        risk_report = analyzer.analyze_risk(index, "Identify any predatory termination clauses or liability gaps.")
        print(risk_report)
    else:
        print("Please provide a valid contract.pdf file.")
