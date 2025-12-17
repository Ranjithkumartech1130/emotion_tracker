# MoodMirror Frontend

Modern web interface for the MoodMirror AI Wellbeing Assistant.

## Features

- **Webcam Integration**: Real-time video capture
- **Glassmorphism UI**: Beautiful, modern design with glass effects
- **Responsive Layout**: Works on desktop and mobile
- **Interactive Tasks**: Clickable task checklist for each emotion
- **Pause/Resume**: Control emotion detection flow

## Setup Instructions

### Method 1: Using Python HTTP Server

```bash
cd frontend
python -m http.server 8000
```

Then open `http://localhost:8000` in your browser.

### Method 2: Using VS Code Live Server

1. Install the **Live Server** extension in VS Code
2. Right-click on `index.html`
3. Select "Open with Live Server"

### Method 3: Using Node.js http-server

```bash
cd frontend
npx http-server -p 8000
```

## Configuration

The frontend connects to the backend API at `http://127.0.0.1:5000` by default.

To change the backend URL, edit `static/js/script.js`:

```javascript
const API_URL = 'http://your-backend-url:5000';
```

## Browser Requirements

- **Modern Browser**: Chrome, Firefox, Edge, Safari (latest versions)
- **HTTPS or localhost**: Webcam access requires secure context
- **Camera Permissions**: Allow camera access when prompted

## Project Structure

```
frontend/
├── index.html              # Main HTML file
├── static/
│   ├── css/
│   │   └── style.css      # Styles with glassmorphism
│   └── js/
│       └── script.js      # Webcam & API logic
└── README.md
```

## Usage

1. **Start the Backend**: Make sure the backend server is running
2. **Open Frontend**: Access via one of the methods above
3. **Allow Camera**: Grant camera permissions when prompted
4. **Start Detection**: Click "Start Camera" button
5. **View Results**: See your emotion and recommended tasks

## Design Features

- **Glassmorphism**: Frosted glass effect panels
- **Gradient Backgrounds**: Dynamic color gradients
- **Smooth Animations**: Bounce effects and transitions
- **Custom Font**: Outfit from Google Fonts
- **Responsive Grid**: Adapts to different screen sizes
