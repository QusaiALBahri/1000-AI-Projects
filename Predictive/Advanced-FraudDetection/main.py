import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

class FraudDetector:
    def __init__(self):
        self.scaler = StandardScaler()
        self.iso_forest = IsolationForest(contamination=0.01, random_state=42)
        self.nn_model = None

    def prepare_data(self, df):
        X = df.drop(columns=['class']) if 'class' in df.columns else df
        X_scaled = self.scaler.fit_transform(X)
        return X_scaled

    def train_unsupervised(self, X_scaled):
        """Uses Isolation Forest to detect anomalies without labels."""
        self.iso_forest.fit(X_scaled)
        return self.iso_forest.predict(X_scaled)

    def build_nn_model(self, input_dim):
        """PyTorch Autoencoder for anomaly detection."""
        self.nn_model = nn.Sequential(
            nn.Linear(input_dim, 16),
            nn.ReLU(),
            nn.Linear(16, 8), 
            nn.ReLU(),
            nn.Linear(8, 16),
            nn.ReLU(),
            nn.Linear(16, input_dim),
            nn.Sigmoid()
        )
        return self.nn_model

    def train_nn(self, X_scaled, epochs=50):
        X_tensor = torch.FloatTensor(X_scaled)
        model = self.build_nn_model(X_scaled.shape[1])
        criterion = nn.MSELoss()
        optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

        for epoch in range(epochs):
            optimizer.zero_grad()
            output = model(X_tensor)
            loss = criterion(output, X_tensor)
            loss.backward()
            optimizer.step()
        
        self.nn_model = model

    def detect_fraud_nn(self, X_scaled, threshold=0.1):
        """Fraud is detected if reconstruction error is high."""
        X_tensor = torch.FloatTensor(X_scaled)
        with torch.no_grad():
            reconstructed = self.nn_model(X_tensor)
            loss = torch.mean((X_tensor - reconstructed)**2, dim=1)
            return (loss > threshold).numpy()

if __name__ == "__main__":
    np.random.seed(42)
    data = np.random.randn(1000, 30)
    df = pd.DataFrame(data)
    
    detector = FraudDetector()
    X_scaled = detector.prepare_data(df)
    
    iso_results = detector.train_unsupervised(X_scaled)
    print(f"Isolation Forest detected {list(iso_results).count(-1)} anomalies.")
    
    detector.train_nn(X_scaled)
    nn_results = detector.detect_fraud_nn(X_scaled)
    print(f"Autoencoder detected {np.sum(nn_results)} anomalies.")
