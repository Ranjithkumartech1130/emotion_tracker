"""
MoodMirror Backend Server
Flask API for emotion detection using TensorFlow
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(__file__))

from models.model_loader import emotion_model
from utils.image_processing import image_processor

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Task mappings for each emotion
TASKS = {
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

# Emotion history for stability
emotion_history = []
HISTORY_SIZE = 5

@app.route('/')
def index():
    return jsonify({
        'status': 'MoodMirror Backend API',
        'version': '2.0',
        'ml_backend': 'TensorFlow/Keras',
        'endpoints': ['/analyze']
    })

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze emotion from webcam image
    
    Expected JSON payload:
    {
        "image": "data:image/jpeg;base64,..."
    }
    
    Returns:
    {
        "emotion": "happy",
        "icon": "😄",
        "tasks": [...],
        "confidence": 0.95
    }
    """
    global emotion_history
    
    try:
        # Get image data from request
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image provided'}), 400
        
        # Preprocess image
        img_array = image_processor.preprocess_base64_image(image_data)
        
        # Predict emotion using DeepFace (it handles face detection internally)
        emotion, confidence = emotion_model.predict_emotion(img_array)
        
        # Add to history for stability
        emotion_history.append(emotion)
        if len(emotion_history) > HISTORY_SIZE:
            emotion_history.pop(0)
        
        # Get most common emotion from history (smoothing)
        if len(emotion_history) >= 3:
            emotion = max(set(emotion_history), key=emotion_history.count)
        
        # Get tasks for this emotion
        task_data = TASKS.get(emotion, TASKS['neutral'])
        
        return jsonify({
            'emotion': emotion,
            'icon': task_data['icon'],
            'tasks': task_data['items'],
            'confidence': confidence
        })
        
    except Exception as e:
        print(f"Error analyzing image: {str(e)}")
        import traceback
        traceback.print_exc()
        
        return jsonify({
            'emotion': 'neutral',
            'icon': '😐',
            'tasks': TASKS['neutral']['items'],
            'error': str(e),
            'confidence': 0.0
        }), 500

if __name__ == '__main__':
    print("=" * 60)
    print("MoodMirror Backend Server v2.0")
    print("=" * 60)
    print("Loading DeepFace ML models...")
    
    # Pre-load the model
    emotion_model.load_model()
    
    print("\nServer starting...")
    print("Backend API: http://127.0.0.1:5000")
    print("Frontend should connect to this URL")
    print("=" * 60)
    
    app.run(debug=True, host='127.0.0.1', port=5000)
