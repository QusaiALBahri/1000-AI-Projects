from sklearn.linear_model import LinearRegression
import numpy as np

class HousePricePredictor:
    def __init__(self):
        self.model = LinearRegression()
        # Dummy Data: [SqFt] -> Price
        X = np.array([[1000], [1500], [2000], [2500]])
        y = np.array([200000, 300000, 400000, 500000])
        self.model.fit(X, y)

    def predict(self, sqft):
        return self.model.predict([[sqft]])[0]

def main():
    predictor = HousePricePredictor()
    print(f"Predicted price for 1800 sqft: ${predictor.predict(1800):.2f}")

if __name__ == "__main__":
    main()
