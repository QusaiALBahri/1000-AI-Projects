# SpamFilter (Simple)

## Overview
A lightweight NLP application that classifies text messages as "Spam" or "Ham" using the Naive Bayes algorithm.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** Scikit-learn (ML), Pandas (Data Handling)

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the main script to train the model on a sample dataset and test specific messages:
```bash
python main.py
```

## AI Tutorial: How Naive Bayes Works
Naive Bayes is a probabilistic classifier based on **Bayes' Theorem**. 

1. **Tokenization:** The text is broken down into individual words.
2. **Counting:** The model counts how many times each word appears in "Spam" messages vs "Ham" messages.
3. **Probability Calculation:** When a new message arrives, the model calculates the probability that the message belongs to the "Spam" class based on the words it contains.
4. **The "Naive" Part:** It is called "naive" because it assumes that every word in the message is independent of the others, which simplifies the math significantly while remaining highly effective for text classification.
