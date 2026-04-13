# HousePricePredictor 🚀

## 📌 Overview
Predicts the price of a house based on its square footage using a simple linear relationship.

**Difficulty:** Very Simple
**Target Audience:** Gen X/Beginners

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** Scikit-Learn, NumPy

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
This is a **Linear Regression** model. It assumes that the relationship between the input (Square Feet) and output (Price) is a straight line.

### The Pipeline
1. **Training:** The model is given a few examples of square footage and their corresponding prices.
2. **Fitting:** The AI finds the best line that minimizes the distance between the actual data points and the line.
3. **Prediction:** For a new square footage, the AI simply finds the corresponding point on that line.

### Key Takeaways
- Linear Regression is the "Hello World" of Machine Learning.
- The formula used is $y = mx + b$, where $m$ is the slope and $b$ is the intercept.
