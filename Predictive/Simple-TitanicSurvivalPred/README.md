# TitanicSurvivalPred (Simple)

## Overview
A predictive model that uses the classic Titanic dataset to determine if a passenger would have survived based on features like age, gender, and class.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** Scikit-learn, Pandas

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
```bash
python main.py
```

## AI Tutorial: Random Forests
A Random Forest is an **Ensemble Learning** method.

1. **Decision Trees:** A single decision tree asks a series of binary questions (e.g., "Is the passenger female?").
2. **The Forest:** Instead of one tree, Random Forest creates hundreds of trees, each trained on a random subset of the data and features.
3. **Voting:** When predicting, every tree in the forest "votes" on the outcome. The majority vote wins.
4. **Why it works:** This prevents "overfitting" (where a model memorizes the training data too well) and provides much higher accuracy than a single decision tree.
