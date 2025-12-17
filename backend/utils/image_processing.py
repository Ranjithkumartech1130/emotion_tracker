"""
Image Processing Utilities
Handles face detection and preprocessing for emotion recognition
"""

import cv2
import numpy as np
from PIL import Image

class ImageProcessor:
    def __init__(self):
        # Load Haar Cascade for face detection
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
    def detect_faces(self, image):
        """
        Detect faces in an image
        
        Args:
            image: numpy array (BGR format)
            
        Returns:
            list of face coordinates [(x, y, w, h), ...]
        """
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        return faces
    
    def extract_face_roi(self, image, face_coords):
        """
        Extract and preprocess face region of interest
        
        Args:
            image: numpy array (BGR format)
            face_coords: tuple (x, y, w, h)
            
        Returns:
            preprocessed face image (48x48 grayscale)
        """
        x, y, w, h = face_coords
        
        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        # Extract face region
        face_roi = gray[y:y+h, x:x+w]
        
        # Resize to model input size
        face_roi = cv2.resize(face_roi, (48, 48))
        
        return face_roi
    
    def preprocess_base64_image(self, base64_string):
        """
        Convert base64 image to numpy array
        
        Args:
            base64_string: base64 encoded image string
            
        Returns:
            numpy array (BGR format)
        """
        import base64
        from io import BytesIO
        
        # Remove data URL prefix if present
        if ',' in base64_string:
            base64_string = base64_string.split(',')[1]
        
        # Decode base64
        image_bytes = base64.b64decode(base64_string)
        image = Image.open(BytesIO(image_bytes))
        
        # Convert to numpy array
        img_array = np.array(image)
        
        # Convert RGB to BGR for OpenCV
        if len(img_array.shape) == 3 and img_array.shape[2] == 3:
            img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        else:
            img_bgr = img_array
            
        return img_bgr

# Global processor instance
image_processor = ImageProcessor()
