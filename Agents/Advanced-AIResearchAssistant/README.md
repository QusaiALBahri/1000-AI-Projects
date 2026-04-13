# AIResearchAssistant (Advanced)

## Overview
An autonomous AI agent capable of browsing the live web, synthesizing information from multiple sources, and writing comprehensive, cited research reports.

## Tech Stack
- **LLM:** GPT-4 (OpenAI)
- **Search Engine:** SerpApi (Google Search API)
- **Agent Framework:** LangChain (OpenAI Functions Agent)

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Obtain a SerpApi key from [serpapi.com](https://serpapi.com).
3. Run: `python main.py`

## Usage
Initialize the `AIResearchAssistant` with your API keys and call `conduct_research("Topic")`. The agent will autonomously decide when to search the web and when to synthesize the findings.

## AI Tutorial: Advanced Concepts
### 1. Autonomous Agents
Unlike a simple chatbot, an agent uses a "Reasoning and Acting" (ReAct) loop. It doesn't just answer; it plans: *"I need to find the current price of X, then I will compare it to Y, then I will summarize."*

### 2. Tool Use (Function Calling)
The agent is provided with a `SerpAPIWrapper`. The LLM is trained to output a specific JSON format when it needs to use a tool. The system executes the search and feeds the results back into the LLM's context.

### 3. Prompt Engineering (Hub)
We use a specialized prompt from the LangChain Hub designed for "Function Agents," which instructs the model to be methodical, cite its sources, and verify information before concluding.
