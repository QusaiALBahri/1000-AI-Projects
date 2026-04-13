import os
from typing import List
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.schema import Document

class CustomKnowledgeBot:
    def __init__(self, api_key: str):
        os.environ["OPENAI_API_KEY"] = api_key
        self.embeddings = OpenAIEmbeddings()
        self.llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)
        self.vector_db = None

    def ingest_data(self, texts: List[str]):
        """Ingests raw text, splits it, and stores it in FAISS."""
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        docs = [Document(page_content=t) for t in texts]
        split_docs = splitter.split_documents(docs)
        
        self.vector_db = FAISS.from_documents(split_docs, self.embeddings)
        print("Knowledge base updated successfully.")

    def ask(self, question: str) -> str:
        """Retrieves relevant context and generates an answer."""
        if not self.vector_db:
            return "Please ingest data first."
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.vector_db.as_retriever(search_kwargs={"k": 3})
        )
        return qa_chain.invoke(question)["result"]

if __name__ == "__main__":
    API_KEY = "your-openai-api-key"
    bot = CustomKnowledgeBot(API_KEY)
    
    company_data = [
        "The company holiday policy allows 25 days of paid leave per year.",
        "Remote work is permitted on Tuesdays and Thursdays.",
        "The CEO is Jane Doe, and the headquarters is in New York."
    ]
    
    bot.ingest_data(company_data)
    print(bot.ask("What is the holiday policy?"))
    print(bot.ask("Who is the CEO?"))
