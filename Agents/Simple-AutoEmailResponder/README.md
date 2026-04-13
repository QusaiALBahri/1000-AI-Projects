# AutoEmailResponder (Simple)

## Overview
An AI Agent designed to automate the first draft of email responses by analyzing the intent of incoming messages.

## Tech Stack
- **Language:** Python 3.x
- **API:** OpenAI GPT-3.5/4
- **Libraries:** `openai`

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your API key:
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

## Usage
```bash
python main.py
```

## AI Tutorial: Agentic Workflows
Unlike a simple chatbot, an **Agent** follows a multi-step reasoning process:

1. **Perception:** The agent "reads" the input (the email).
2. **Analysis (Reasoning):** Instead of replying immediately, the agent first performs a classification step to understand the *intent* (e.g., is this a complaint or a question?).
3. **Action:** Based on the analysis, the agent selects the appropriate tone and content for the response.
4. **Modular Design:** By separating `analyze_email` and `draft_response`, we can easily add more logic (like checking a database for pricing) before the final draft is written.
