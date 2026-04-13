# FaceDetection (Simple)

## Overview
A Computer Vision project that detects human faces in a real-time video stream using OpenCV.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** OpenCV

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the script and allow access to your webcam:
```bash
python main.py
```

## AI Tutorial: Haar Cascades
Haar Cascades are a machine learning object detection method used to identify objects in images.

1. **Haar Features:** The algorithm looks for specific patterns of light and dark pixels (e.g., the bridge of the nose is usually lighter than the eyes).
2. **Integral Images:** To speed up calculations, it uses "Integral Images" to calculate the sum of pixels in a rectangular area instantly.
3. **Cascading:** Instead of checking every feature on every part of the image, it uses a "cascade" of classifiers. If a region fails the first simple test, it is immediately discarded. Only regions that pass all stages are marked as a "face."
