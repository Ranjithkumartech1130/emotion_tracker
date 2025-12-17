# MoodMirror Backend

Flask-based backend API for emotion detection using TensorFlow/Keras.

## Features

- **Real-time Emotion Detection**: Uses TensorFlow CNN model for facial expression recognition
- **7 Emotion Classes**: Happy, Sad, Angry, Neutral, Surprise, Fear, Disgust
- **Face Detection**: OpenCV Haar Cascade for robust face detection
- **REST API**: Simple JSON API for frontend integration
- **Emotion Smoothing**: History-based smoothing for stable predictions

## Setup Instructions

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Run the Server

```bash
python app.py
```

The server will start on `http://127.0.0.1:5000`

## API Endpoints

### `GET /`
Health check endpoint

**Response:**
```json
{
  "status": "MoodMirror Backend API",
  "version": "2.0",
  "ml_backend": "TensorFlow/Keras",
  "endpoints": ["/analyze"]
}
```

### `POST /analyze`
Analyze emotion from webcam image

**Request:**
```json
{
  "image": "data:image/jpeg;base64,..."
}
```

**Response:**
```json
{
  "emotion": "happy",
  "icon": "😄",
  "tasks": ["Send a compliment...", "Write down 3 things..."],
  "confidence": 0.95
}
```

## ML Model

The backend uses a CNN model for emotion detection:
- **Input**: 48x48 grayscale face images
- **Output**: 7 emotion probabilities
- **Architecture**: 3 Conv2D layers + Dense layers

### Using a Pre-trained Model

For better accuracy, you can download a pre-trained FER model:

1. Download a pre-trained model (e.g., from Kaggle FER2013 dataset)
2. Save as `backend/models/emotion_model.h5`
3. Restart the server

## Project Structure

```
backend/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── models/
│   └── model_loader.py    # ML model management
└── utils/
    └── image_processing.py # Image preprocessing
```

## Development

- **Debug Mode**: Enabled by default in `app.py`
- **CORS**: Enabled for frontend communication
- **Port**: 5000 (configurable in `app.py`)
