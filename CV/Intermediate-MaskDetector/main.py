import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D
from tensorflow.keras.models import Model
import numpy as np
import cv2

class MaskDetector:
    def __init__(self, model_path=None):
        self.img_size = (224, 224)
        if model_path:
            self.model = tf.keras.models.load_model(model_path)
        else:
            self.model = self._build_model()

    def _build_model(self):
        base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
        base_model.trainable = False 

        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(128, activation='relu')(x)
        predictions = Dense(2, activation='softmax')(x) 

        model = Model(inputs=base_model.input, outputs=predictions)
        model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
        return model

    def predict_mask(self, frame):
        img = cv2.resize(frame, self.img_size)
        img = tf.keras.applications.mobilenet_v2.preprocess_input(img)
        img = np.expand_dims(img, axis=0)

        prediction = self.model.predict(img)
        class_idx = np.argmax(prediction)
        
        labels = {0: "No Mask", 1: "Mask"}
        return labels[class_idx], prediction[0][class_idx]

if __name__ == "__main__":
    detector = MaskDetector()
    cap = cv2.VideoCapture(0)
    
    while True:
        ret, frame = cap.read()
        if not ret: break
        
        label, confidence = detector.predict_mask(frame)
        
        color = (0, 255, 0) if label == "Mask" else (0, 0, 255)
        cv2.putText(frame, f"{label}: {confidence:.2f}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        
        cv2.imshow('Mask Detector', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()
