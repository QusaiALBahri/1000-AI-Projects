# SentimentAnalyzer 🚀

## 📌 Overview
A basic positive/negative text classifier that determines the emotional tone of a piece of text.

**Difficulty:** Very Simple
**Target Audience:** Gen Z/Beginners

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** TextBlob

## 🚀 Installation
```bash
pip install -r requirements.txt
```

## 💻 Usage
```bash
python main.py
```

## 🎓 AI Tutorial: How it Works
### The Concept
This project uses **Lexicon-based Sentiment Analysis**. It relies on a pre-defined dictionary of words that have assigned "polarity" scores (e.g., "love" is positive, "terrible" is negative).

### The Pipeline
1. **Input:** A string of text.
2. **Analysis:** TextBlob calculates the average polarity of all words in the sentence.
3. **Classification:** 
   - Polarity > 0 $\rightarrow$ Positive
   - Polarity < 0 $\rightarrow$ Negative
   - Polarity = 0 $\rightarrow$ Neutral

### Key Takeaways
- Sentiment analysis is the foundation of customer feedback systems.
- Lexicon-based approaches are fast but struggle with sarcasm.
