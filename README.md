# MoodMirror - AI Wellbeing Assistant

A professional web-based Facial Expression Recognition System that detects your mood in real-time and suggests personalized wellbeing activities.

## 🎯 Project Structure

```
AI Mandallam/
├── frontend/                 # Web interface
│   ├── index.html           # Main HTML file
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css   # Glassmorphism styles
│   │   └── js/
│   │       └── script.js   # Webcam & API integration
│   └── README.md
│
├── backend/                  # Flask API + ML models
│   ├── app.py               # Flask application
│   ├── requirements.txt     # Python dependencies
│   ├── models/
│   │   ├── model_loader.py # TensorFlow model management
│   │   └── __init__.py
│   ├── utils/
│   │   ├── image_processing.py  # Face detection & preprocessing
│   │   └── __init__.py
│   └── README.md
│
└── README.md                # This file
```

## 🚀 Quick Start

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the backend server:**
   ```bash
   python app.py
   ```

   The backend will start on `http://127.0.0.1:5000`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Start a local server:**
   
   **Option A - Python:**
   ```bash
   python -m http.server 8000
   ```
   
   **Option B - VS Code Live Server:**
   - Install Live Server extension
   - Right-click `index.html` → "Open with Live Server"

3. **Open in browser:**
   ```
   http://localhost:8000
   ```

## ✨ Features

### Real-time Emotion Detection
- Uses **TensorFlow/Keras** CNN model for facial expression recognition
- Detects 7 emotions: Happy, Sad, Angry, Neutral, Surprise, Fear, Disgust
- **OpenCV** Haar Cascade for robust face detection
- History-based smoothing for stable predictions

### Smart Wellbeing Recommendations
- Personalized task suggestions for each emotion
- Interactive checklist to track completed activities
- Pause/Resume detection control

### Modern UI/UX
- **Glassmorphism** design with frosted glass effects
- Responsive layout for all screen sizes
- Smooth animations and transitions
- Real-time webcam preview with mirror effect

### Privacy First
- All processing happens locally or on your server
- No video data sent to external services
- Webcam stream stays in your browser

## 🛠 Tech Stack

### Frontend
- **HTML5, CSS3, JavaScript** (Vanilla)
- **Google Fonts** (Outfit)
- **Webcam API** for video capture
- **Canvas API** for image processing

### Backend
- **Flask** - Web framework
- **TensorFlow/Keras** - Deep learning
- **OpenCV** - Computer vision
- **NumPy** - Numerical computing
- **Pillow** - Image processing
- **Flask-CORS** - Cross-origin support

## 📊 ML Model Details

- **Architecture**: Convolutional Neural Network (CNN)
- **Input**: 48x48 grayscale face images
- **Output**: 7 emotion probabilities
- **Layers**: 3 Conv2D + MaxPooling + Dense layers
- **Framework**: TensorFlow 2.15

### Using a Pre-trained Model

For better accuracy, download a pre-trained FER2013 model:

1. Download from Kaggle or train your own
2. Save as `backend/models/emotion_model.h5`
3. Restart the backend server

The system will automatically use the pre-trained model if available.

## 🔧 Configuration

### Backend Port
Edit `backend/app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5000)
```

### Frontend API URL
Edit `frontend/static/js/script.js`:
```javascript
const API_URL = 'http://127.0.0.1:5000';
```

## 📝 API Documentation

### `POST /analyze`

Analyze emotion from webcam image.

**Request:**
```json
{
  "image": "data:image/jpeg;base64,/9j/4AAQ..."
}
```

**Response:**
```json
{
  "emotion": "happy",
  "icon": "😄",
  "tasks": [
    "Send a compliment to a friend or colleague.",
    "Write down 3 things you are grateful for right now.",
    "Take a selfie and save this moment.",
    "Treat yourself to a small reward (coffee, snack, etc)."
  ],
  "confidence": 0.95
}
```

## 🎨 Customization

### Adding New Emotions

1. Update `TASKS` dictionary in `backend/app.py`
2. Train model with new emotion classes
3. Update `emotion_labels` in `backend/models/model_loader.py`

### Styling

All styles are in `frontend/static/css/style.css`. Customize:
- Colors: CSS variables in `:root`
- Animations: `@keyframes` sections
- Layout: Grid and flexbox properties

## 🐛 Troubleshooting

### Camera Not Working
- Ensure you're using HTTPS or localhost
- Check browser permissions
- Try a different browser

### Backend Connection Error
- Verify backend is running on port 5000
- Check CORS settings in `backend/app.py`
- Update API_URL in frontend JavaScript

### Model Loading Issues
- Ensure TensorFlow is installed correctly
- Check Python version (3.8-3.11 recommended)
- Verify all dependencies are installed

## 📄 License

This project is open source and available for educational purposes.

## 👥 Credits

- **ML Framework**: TensorFlow
- **Face Detection**: OpenCV
- **Design**: Custom Glassmorphism UI
- **Font**: Outfit by Google Fonts

---

**Built with ❤️ for mental wellbeing**
