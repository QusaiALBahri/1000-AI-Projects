# StoryCoWriter (Simple)

## Overview
A Generative AI application that acts as a collaborative writing partner, using a Large Language Model (LLM) to expand on user-written narratives.

## Tech Stack
- **Language:** Python 3.x
- **API:** OpenAI GPT-3.5/4 (or Gemini)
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

## AI Tutorial: Prompt Engineering for Creativity
This project utilizes **Zero-Shot Prompting** to guide the AI.

1. **Role Prompting:** By telling the AI "You are a creative co-writer," we set the persona, which influences the vocabulary and style of the output.
2. **Context Window:** The AI receives the entire story so far. This allows it to maintain "state" and remember characters or plot points mentioned earlier.
3. **Temperature:** We use a `temperature` of 0.7. A higher temperature increases randomness and creativity, while a lower temperature makes the output more deterministic and focused.
