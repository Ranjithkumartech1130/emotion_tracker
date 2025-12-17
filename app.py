from flask import Flask, render_template, request, jsonify
import cv2
import numpy as np
import base64
from PIL import Image
from io import BytesIO
import random

app = Flask(__name__)

# Task mappings (same as frontend)
tasks = {
    'happy': {
        'items': [
            "Send a compliment to a friend or colleague.",
            "Write down 3 things you are grateful for right now.",
            "Take a selfie and save this moment.",
            "Treat yourself to a small reward (coffee, snack, etc)."
        ],
        'icon': "😄"
    },
    'sad': {
        'items': [
            "Drink a glass of water to hydrate.",
            "Listen to your favorite uplifting song.",
            "Step outside or look out a window for 2 minutes.",
            "Do a quick stretch to release body tension."
        ],
        'icon': "😢"
    },
    'angry': {
        'items': [
            "Take 5 deep breaths (4-7-8 technique).",
            "Count backwards from 20 slowly.",
            "Walk away from the screen for a minute.",
            "Release tension: Squeeze fists tight, then let go."
        ],
        'icon': "😠"
    },
    'neutral': {
        'items': [
            "Declutter one small area of your desk.",
            "Plan your top 3 goals for tomorrow.",
            "Read one page of a book or article.",
            "Do a 1-minute plank or stretch."
        ],
        'icon': "😐"
    },
    'surprise': {
        'items': [
            "Name 5 things you can see around you.",
            "Write down what just surprised you.",
            "Take a slow sip of a warm beverage.",
            "Check your pulse and breathe slowly."
        ],
        'icon': "😲"
    },
    'fear': {
        'items': [
            "Identify 3 things you can hear right now.",
            "Plant your feet firmly on the ground.",
            "Repeat a positive affirmation: 'I am safe.'",
            "Wrap yourself in a blanket or hoodie."
        ],
        'icon': "😨"
    },
    'disgust': {
        'items': [
            "Wash your face with cool water.",
            "Change your environment (go to another room).",
            "Smell something pleasant (coffee, perfume).",
            "Watch a funny video to reset your mood."
        ],
        'icon': "🤢"
    }
}

# Simple emotion detection using OpenCV Haar Cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Emotion history for stability
emotion_history = []
HISTORY_SIZE = 5

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    global emotion_history
    
    try:
        # Get image data from request
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        # Decode base64 image
        image_data = image_data.split(',')[1]  # Remove data:image/jpeg;base64, prefix
        image_bytes = base64.b64decode(image_data)
        image = Image.open(BytesIO(image_bytes))
        
        # Convert to numpy array
        img_array = np.array(image)
        
        # Convert RGB to BGR for OpenCV
        img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        if len(faces) == 0:
            # No face detected, return neutral
            return jsonify({
                'emotion': 'neutral',
                'icon': tasks['neutral']['icon'],
                'tasks': tasks['neutral']['items']
            })
        
        # Simple heuristic-based emotion detection
        # In a real implementation, you would use a trained ML model
        # For now, we'll use image brightness and contrast as simple features
        
        # Get the first face region
        (x, y, w, h) = faces[0]
        face_roi = gray[y:y+h, x:x+w]
        
        # Calculate simple features
        brightness = np.mean(face_roi)
        contrast = np.std(face_roi)
        
        # Simple rule-based emotion classification
        # This is a placeholder - in production you'd use a real ML model
        emotions_list = ['happy', 'neutral', 'sad', 'surprise']
        
        # Use brightness and contrast to influence emotion selection
        if brightness > 120:
            emotion = random.choice(['happy', 'surprise', 'neutral'])
        elif brightness < 80:
            emotion = random.choice(['sad', 'neutral'])
        else:
            emotion = random.choice(emotions_list)
        
        # Add to history for stability
        emotion_history.append(emotion)
        if len(emotion_history) > HISTORY_SIZE:
            emotion_history.pop(0)
        
        # Get most common emotion from history
        if len(emotion_history) >= 3:
            emotion = max(set(emotion_history), key=emotion_history.count)
        
        # Get tasks for this emotion
        task_data = tasks.get(emotion, tasks['neutral'])
        
        return jsonify({
            'emotion': emotion,
            'icon': task_data['icon'],
            'tasks': task_data['items']
        })
        
    except Exception as e:
        print(f"Error analyzing image: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'emotion': 'neutral',
            'icon': '😐',
            'tasks': tasks['neutral']['items'],
            'error': str(e)
        })

if __name__ == '__main__':
    print("Starting MoodMirror Backend Server...")
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True, host='127.0.0.1', port=5000)
