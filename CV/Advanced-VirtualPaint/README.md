# VirtualPaint (Advanced)

## Overview
A real-time computer vision application that allows users to draw on their screen using hand gestures. It uses hand-landmark detection to track the index finger as a brush.

## Tech Stack
- **CV Framework:** OpenCV
- **Hand Tracking:** MediaPipe
- **Math:** NumPy

## Installation
1. Install dependencies: `pip install -r requirements.txt`
2. Ensure you have a working webcam.
3. Run: `python main.py`

## Usage
- **Drawing Mode:** Raise only your index finger to draw.
- **Selection/Stop Mode:** Raise both index and middle fingers to stop drawing or move the cursor.
- **Exit:** Press 'q' to quit.

## AI Tutorial: Advanced Concepts
### 1. Hand Landmark Model
MediaPipe uses a machine learning pipeline to identify 21 3D landmarks on a human hand. We specifically track landmark 8 (Index Finger Tip) to determine the coordinates of the "pen."

### 2. Image Masking & Bitwise Operations
To overlay the drawing on the live video, we create a separate black canvas. We use `cv2.bitwise_and` and `cv2.bitwise_or` to merge the colored lines from the canvas onto the original RGB video stream without losing the background.

### 3. Euclidean Distance for State Switching
The app switches between "Drawing" and "Moving" by calculating the distance between the index and middle finger tips using the Pythagorean theorem ($\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}$).
