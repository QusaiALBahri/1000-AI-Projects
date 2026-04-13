import os
from typing import List
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SerpAPIWrapper
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain import hub

class AIResearchAssistant:
    def __init__(self, openai_key: str, serp_key: str):
        os.environ["OPENAI_API_KEY"] = openai_key
        os.environ["SERPAPI_API_KEY"] = serp_key
        
        self.llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)
        self.search = SerpAPIWrapper()
        
        self.tools = [self.search]
        self.prompt = hub.pull("hw-agents-plugin/openai-functions-agent")
        
        self.agent = create_openai_functions_agent(self.llm, self.tools, self.prompt)
        self.executor = AgentExecutor(agent=self.agent, tools=self.tools, verbose=True)

    def conduct_research(self, topic: str) -> str:
        """Researches a topic and writes a cited report."""
        query = f"Perform a deep dive research on {topic}. Find current statistics, key players, and recent developments. Write a detailed report with citations."
        return self.executor.invoke({"input": query})["output"]

if __name__ == "__main__":
    OPENAI_KEY = "your-openai-key"
    SERP_KEY = "your-serpapi-key"
    
    assistant = AIResearchAssistant(OPENAI_KEY, SERP_KEY)
    report = assistant.conduct_research("The impact of Quantum Computing on modern cryptography in 2026")
    print("\n--- FINAL REPORT ---\n")
    print(report)
