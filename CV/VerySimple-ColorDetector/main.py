import cv2
import numpy as np

class ColorDetector:
    def detect_color(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            return "Image not found"
        # Get center pixel color
        h, w, _ = img.shape
        pixel_center = img[h//2, w//2]
        b, g, r = pixel_center
        return (r, g, b)

def main():
    detector = ColorDetector()
    # Replace 'test.jpg' with a real path to test
    print(f"Center Pixel RGB: {detector.detect_color('test.jpg')}")

if __name__ == "__main__":
    main()
