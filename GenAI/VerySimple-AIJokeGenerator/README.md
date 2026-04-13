# AIJokeGenerator 🚀

## 📌 Overview
Uses a Large Language Model (LLM) to generate puns and jokes based on any given topic.

**Difficulty:** Very Simple
**Target Audience:** Gen Z

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** OpenAI API

## 🚀 Installation
```bash
pip install -r requirements.txt
```
*Note: You need an OpenAI API Key set as an environment variable `OPENAI_API_KEY`.*

## 💻 Usage
```bash
python main.py
```

## 🎓 AI Tutorial: How it Works
### The Concept
This project utilizes **Generative AI** via a pre-trained Transformer model. Instead of following a set of rules, the AI predicts the next most likely token (word) based on the prompt.

### The Pipeline
1. **Prompting:** A request is sent to the API (e.g., "Tell me a joke about Python").
2. **Inference:** The LLM processes the prompt through billions of parameters.
3. **Generation:** The model outputs a coherent, humorous response.

### Key Takeaways
- Prompt Engineering is the art of guiding an AI to get the best possible output.
- API-based AI allows us to use massive models without needing a supercomputer.
