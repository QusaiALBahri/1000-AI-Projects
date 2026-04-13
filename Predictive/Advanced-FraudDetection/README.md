# FraudDetection (Advanced)

## Overview
A hybrid anomaly detection system for financial transactions. It combines a traditional ML approach (Isolation Forest) with a Deep Learning approach (PyTorch Autoencoder) to identify fraudulent patterns in high-dimensional data.

## Tech Stack
- **Deep Learning:** PyTorch
- **ML Algorithms:** Scikit-Learn (Isolation Forest)
- **Data Processing:** Pandas, NumPy

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Run: `python main.py`

## Usage
The system processes a dataset of transactions. It trains an Autoencoder to learn the "normal" pattern of transactions. Any transaction that the model cannot accurately reconstruct (high MSE loss) is flagged as potential fraud.

## AI Tutorial: Advanced Concepts
### 1. Isolation Forest
Unlike standard classifiers, Isolation Forest isolates anomalies by randomly selecting a feature and a split value. Because anomalies are "few and different," they are isolated much faster than normal points.

### 2. Autoencoders for Anomaly Detection
An Autoencoder is a neural network trained to compress data into a bottleneck layer and then reconstruct it. 
- **Normal Data:** The model learns to reconstruct it perfectly.
- **Fraudulent Data:** Since it doesn't fit the learned pattern, the reconstruction error (MSE) is high.

### 3. Feature Scaling
Financial data often has extreme variances. We use `StandardScaler` to ensure all features have a mean of 0 and variance of 1, preventing the neural network from being biased toward large numbers.
