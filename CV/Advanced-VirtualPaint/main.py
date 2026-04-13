import cv2
import mediapipe as mp
import numpy as np

class VirtualPaint:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
        self.mp_draw = mp.solutions.drawing_utils
        
        # Canvas setup
        self.canvas = None
        self.prev_x, self.prev_y = 0, 0
        self.color = (255, 0, 0) # Default Blue
        self.brush_thickness = 5

    def get_finger_positions(self, frame):
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)
        
        if results.multi_hand_landmarks:
            for hand_lms in results.multi_hand_landmarks:
                # Index finger tip (ID 8) and Middle finger tip (ID 12)
                index_tip = hand_lms.landmark[8]
                middle_tip = hand_lms.landmark[12]
                
                h, w, _ = frame.shape
                cx, cy = int(index_tip.x * w), int(index_tip.y * h)
                mx, my = int(middle_tip.x * w), int(middle_tip.y * h)
                
                return cx, cy, mx, my
        return None, None, None, None

    def run(self):
        cap = cv2.VideoCapture(0)
        # Initialize canvas as a black image
        ret, frame = cap.read()
        self.canvas = np.zeros_like(frame)

        while cap.isOpened():
            success, frame = cap.read()
            if not success: break
            
            cx, cy, mx, my = self.get_finger_positions(frame)

            if cx is not None:
                # Distance between index and middle finger to determine mode
                dist = np.hypot(cx - mx, cy - my)
                
                if dist < 40: # Selection Mode (Two fingers up)
                    cv2.circle(frame, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                else: # Drawing Mode (Only index finger up)
                    if self.prev_x == 0 and self.prev_y == 0:
                        self.prev_x, self.prev_y = cx, cy
                    
                    cv2.line(self.canvas, (self.prev_x, self.prev_y), (cx, cy), self.color, self.brush_thickness)
                    self.prev_x, self.prev_y = cx, cy
            else:
                self.prev_x, self.prev_y = 0, 0

            # Merge canvas with original frame
            img_gray = cv2.cvtColor(self.canvas, cv2.COLOR_BGR2GRAY)
            _, img_inv = cv2.threshold(img_gray, 50, 255, cv2.THRESH_BINARY_INV)
            img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
            frame = cv2.bitwise_and(frame, img_inv)
            frame = cv2.bitwise_or(frame, self.canvas)

            cv2.imshow("Virtual Paint", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'): break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    app = VirtualPaint()
    app.run()
