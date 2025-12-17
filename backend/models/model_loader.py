"""
Model Loader for Emotion Detection
Uses DeepFace library for robust emotion detection
"""

from deepface import DeepFace
import numpy as np
import cv2

class EmotionModel:
    def __init__(self):
        self.emotion_labels = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        print("Emotion model initialized with DeepFace")
        
    def load_model(self):
        """DeepFace loads models automatically on first use"""
        print("DeepFace will load models on first prediction...")
        print("This may take a moment on first run.")
    
    def predict_emotion(self, face_image_bgr):
        """
        Predict emotion from a face image using DeepFace
        
        Args:
            face_image_bgr: numpy array in BGR format (OpenCV format)
            
        Returns:
            tuple: (emotion_label, confidence)
        """
        try:
            # DeepFace expects BGR format (OpenCV format)
            result = DeepFace.analyze(
                face_image_bgr,
                actions=['emotion'],
                enforce_detection=False,
                detector_backend='opencv'
            )
            
            # Extract emotion results
            if isinstance(result, list):
                result = result[0]
            
            emotions = result['emotion']
            dominant_emotion = result['dominant_emotion']
            confidence = emotions[dominant_emotion] / 100.0  # Convert to 0-1 scale
            
            return dominant_emotion, confidence
            
        except Exception as e:
            print(f"DeepFace prediction error: {e}")
            # Return neutral as fallback
            return 'neutral', 0.5

# Global model instance
emotion_model = EmotionModel()
