# ColorDetector 🚀

## 📌 Overview
Identifies the dominant color of the center pixel in an image.

**Difficulty:** Very Simple
**Target Audience:** Gen Z

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** OpenCV, NumPy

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
Images are represented as 3D arrays (Height, Width, Channels). In OpenCV, the default color space is **BGR** (Blue, Green, Red) instead of the standard RGB.

### The Pipeline
1. **Image Loading:** The image is read into a NumPy array.
2. **Coordinate Selection:** The script calculates the center coordinates $(h/2, w/2)$.
3. **Pixel Extraction:** It extracts the BGR values at that specific coordinate.

### Key Takeaways
- Understanding how computers "see" images as numbers is the first step in Computer Vision.
- BGR vs RGB is a common point of confusion for beginners.
