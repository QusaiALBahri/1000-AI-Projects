import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import joblib

class CreditScoringModel:
    def __init__(self):
        self.scaler = StandardScaler()
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)

    def prepare_data(self, df):
        X = df.drop('target', axis=1)
        y = df['target']

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)

        return X_train_scaled, X_test_scaled, y_train, y_test

    def train(self, X_train, y_train):
        self.model.fit(X_train, y_train)

    def evaluate(self, X_test, y_test):
        predictions = self.model.predict(X_test)
        probs = self.model.predict_proba(X_test)[:, 1]
        
        print("\n--- Classification Report ---")
        print(classification_report(y_test, predictions))
        print(f"ROC-AUC Score: {roc_auc_score(y_test, probs):.4f}")

    def save_model(self):
        joblib.dump((self.model, self.scaler), "credit_model.pkl")

if __name__ == "__main__":
    np.random.seed(42)
    data = {
        'income': np.random.randint(20000, 100000, 1000),
        'age': np.random.randint(18, 70, 1000),
        'loan_amount': np.random.randint(1000, 50000, 1000),
        'credit_history': np.random.randint(0, 2, 1000),
        'target': np.random.randint(0, 2, 1000)
    }
    df = pd.DataFrame(data)

    scoring_ai = CreditScoringModel()
    X_train, X_test, y_train, y_test = scoring_ai.prepare_data(df)
    
    scoring_ai.train(X_train, y_train)
    scoring_ai.evaluate(X_test, y_test)
    scoring_ai.save_model()
    print("\nModel saved as credit_model.pkl")
