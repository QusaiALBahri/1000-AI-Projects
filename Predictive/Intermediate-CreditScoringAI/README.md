# CreditScoringAI (Intermediate)

## Overview
A predictive model that determines the likelihood of a loan applicant defaulting on their credit based on financial indicators.

## Tech Stack
- **Language:** Python
- **Library:** Scikit-learn
- **Data Handling:** Pandas, Numpy

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the script:
   ```bash
   python main.py
   ```

## AI Tutorial: Feature Scaling & Evaluation
### Why Feature Scaling?
In this project, we use `StandardScaler`. Scaling transforms data so it has a mean of 0 and a standard deviation of 1, ensuring no single feature dominates the model due to its scale.

### Random Forest vs. Logistic Regression
**Random Forest** is an ensemble of decision trees. It handles non-linear relationships better and is less prone to overfitting if tuned correctly.

### Evaluation Metrics
- **Precision/Recall:** Crucial for credit scoring to avoid "False Negatives" (predicting someone is safe when they will default).
- **ROC-AUC:** Measures the model's ability to distinguish between classes.
