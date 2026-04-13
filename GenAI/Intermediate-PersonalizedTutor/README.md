# PersonalizedTutor (Intermediate)

## Overview
An interactive AI tutor that doesn't just provide answers, but guides students through a subject using the Socratic method (step-by-step questioning).

## Tech Stack
- **LLM:** OpenAI GPT-4
- **Orchestration:** LangChain
- **Memory:** ConversationBufferMemory

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set your OpenAI API Key in `main.py`.

## Usage
1. Run the script:
   ```bash
   python main.py
   ```
2. Enter the subject you want to learn and start the conversation.

## AI Tutorial: Agentic Prompting & Socratic Method
### The Socratic Method
Unlike a standard chatbot that acts as an encyclopedia, a "Tutor Agent" must act as a facilitator. This is achieved through **System Prompting**. By explicitly telling the AI to "not give the full answer immediately," we change the model's behavior from *completion* to *instructional guidance*.

### LangChain's Role
LangChain allows us to decouple the LLM from the application logic. In this project:
1. **SystemMessage:** Sets the persona and constraints.
2. **HumanMessage:** Passes the user's query.
3. **Temperature:** Set to `0.7` to allow for a natural, conversational flow.
