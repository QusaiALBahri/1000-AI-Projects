# MaskDetector (Intermediate)

## Overview
A real-time computer vision application that detects whether a person is wearing a face mask using a deep learning model.

## Tech Stack
- **Framework:** TensorFlow / Keras
- **Architecture:** MobileNetV2 (Transfer Learning)
- **Library:** OpenCV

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
2. The webcam will open. Press 'q' to exit.

## AI Tutorial: Transfer Learning & MobileNet
### What is Transfer Learning?
Transfer learning is a technique where a model developed for one task is reused as the starting point for a model on a second task. Instead of training a massive neural network from scratch, we use a pre-trained model.

### Why MobileNetV2?
MobileNetV2 is designed for mobile and embedded devices. It uses **Depthwise Separable Convolutions**, which drastically reduce the number of parameters and computation time compared to standard convolutions.

### The Process:
1. **Freezing:** We freeze the "base" layers of MobileNetV2.
2. **Custom Head:** We replace the final classification layer with a new dense layer tailored to our two classes: `Mask` and `No Mask`.
3. **Fine-tuning:** Only the new top layers are trained on the mask dataset.
