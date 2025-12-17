const video = document.getElementById('webcam');
const canvas = document.getElementById('overlay');
const startBtn = document.getElementById('startBtn');
const loadingState = document.getElementById('loadingState');
const currentEmotionEl = document.getElementById('currentEmotion');
const emotionIconEl = document.getElementById('emotionIcon');
const taskListEl = document.getElementById('taskList');
const pauseBtn = document.getElementById('pauseBtn');

let isModelLoaded = false;
let isStreamStarted = false;
let isPaused = false;
let expressionHistory = []; // For stabilizing results
const HISTORY_SIZE = 20; // Number of frames to average

// Extended Task Mappings
const tasks = {
    happy: {
        items: [
            "Send a compliment to a friend or colleague.",
            "Write down 3 things you are grateful for right now.",
            "Take a selfie and save this moment.",
            "Treat yourself to a small reward (coffee, snack, etc)."
        ],
        icon: "😄"
    },
    sad: {
        items: [
            "Drink a glass of water to hydrate.",
            "Listen to your favorite uplifting song.",
            "Step outside or look out a window for 2 minutes.",
            "Do a quick stretch to release body tension."
        ],
        icon: "😢"
    },
    angry: {
        items: [
            "Take 5 deep breaths (4-7-8 technique).",
            "Count backwards from 20 slowly.",
            "Walk away from the screen for a minute.",
            "Release tension: Squeeze fists tight, then let go."
        ],
        icon: "😠"
    },
    neutral: {
        items: [
            "Declutter one small area of your desk.",
            "Plan your top 3 goals for tomorrow.",
            "Read one page of a book or article.",
            "Do a 1-minute plank or stretch."
        ],
        icon: "😐"
    },
    surprised: {
        items: [
            "Name 5 things you can see around you.",
            "Write down what just surprised you.",
            "Take a slow sip of a warm beverage.",
            "Check your pulse and breathe slowly."
        ],
        icon: "😲"
    },
    fearful: {
        items: [
            "Identify 3 things you can hear right now.",
            "Plant your feet firmly on the ground.",
            "Repeat a positive affirmation: 'I am safe.'",
            "Wrap yourself in a blanket or hoodie."
        ],
        icon: "😨"
    },
    disgusted: {
        items: [
            "Wash your face with cool water.",
            "Change your environment (go to another room).",
            "Smell something pleasant (coffee, perfume).",
            "Watch a funny video to reset your mood."
        ],
        icon: "🤢"
    }
};

// Pause/Resume Logic
pauseBtn.addEventListener('click', () => {
    isPaused = !isPaused;
    if (isPaused) {
        pauseBtn.innerHTML = '<span class="icon">▶</span> Resume Detection';
        pauseBtn.style.background = 'linear-gradient(90deg, #11998e, #38ef7d)'; // Visual feedback
    } else {
        pauseBtn.innerHTML = '<span class="icon">⏸</span> Pause Detection';
        pauseBtn.style.background = ''; // Reset to default class style
    }
});

// ... (loadModels and startVideo functions remain largely the same, skipped for brevity in this specific patch logic but would be here in full file) ...

// Helper: Stabilize Expression
function getStabilizedExpression(newExpression) {
    expressionHistory.push(newExpression);
    if (expressionHistory.length > HISTORY_SIZE) {
        expressionHistory.shift();
    }

    // Count frequency
    const counts = {};
    expressionHistory.forEach(exp => {
        counts[exp] = (counts[exp] || 0) + 1;
    });

    // Find most frequent
    return Object.keys(counts).reduce((a, b) => counts[a] > counts[b] ? a : b);
}

// Helper: Render Task List
let lastRenderedEmotion = null;

function renderTasks(emotion) {
    // Prevent re-rendering if it's the same emotion (avoids flickering list)
    if (lastRenderedEmotion === emotion) return;
    lastRenderedEmotion = emotion;

    const data = tasks[emotion];
    if (!data) return;

    currentEmotionEl.innerText = emotion;
    emotionIconEl.innerText = data.icon;

    // Clear list
    taskListEl.innerHTML = '';

    // Create list items
    data.items.forEach((taskText, index) => {
        const li = document.createElement('li');
        li.className = 'task-item';
        li.onclick = () => li.classList.toggle('completed');

        li.innerHTML = `
            <div class="custom-checkbox"></div>
            <span>${taskText}</span>
        `;

        taskListEl.appendChild(li);
    });
}


// Load Models
async function loadModels() {
    loadingState.classList.remove('hidden');
    startBtn.disabled = true;

    // Use the official maintainer's model repository
    const modelUrl = 'https://vladmandic.github.io/face-api/model/';

    try {
        await Promise.all([
            faceapi.nets.tinyFaceDetector.loadFromUri(modelUrl),
            faceapi.nets.faceLandmark68Net.loadFromUri(modelUrl),
            faceapi.nets.faceRecognitionNet.loadFromUri(modelUrl),
            faceapi.nets.faceExpressionNet.loadFromUri(modelUrl)
        ]);
        isModelLoaded = true;
        console.log("Models Loaded");
        loadingState.classList.add('hidden');
        startBtn.disabled = false;
        startBtn.innerHTML = '<span class="icon">▶</span> Start Camera';
    } catch (error) {
        console.error("Error loading models:", error);
        loadingState.innerHTML = `
            <div style="text-align:center; color:#ff6b6b">
                <p>Error loading AI models.</p>
                <p style="font-size:0.8rem; opacity:0.8">If you are opening this file directly, please use a local server (e.g., Live Server in VS Code) to avoid CORS issues.</p>
            </div>`;
    }
}

// Start Video Stream
async function startVideo() {
    if (!isModelLoaded) return;

    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: {} });
        video.srcObject = stream;
        isStreamStarted = true;
        startBtn.innerHTML = '<span class="icon">⏹</span> Stop Camera';
        startBtn.onclick = stopVideo;
    } catch (err) {
        console.error("Error accessing webcam:", err);
        let msg = "Could not access webcam. Please allow camera permissions.";
        if (window.location.protocol === 'file:') {
            msg += "\n\nNOTE: Browsers often block webcam access on 'file://' URLs. Please serve this folder using a local server.";
        }
        alert(msg);
    }
}

function stopVideo() {
    const stream = video.srcObject;
    if (stream) {
        const tracks = stream.getTracks();
        tracks.forEach(track => track.stop());
    }
    video.srcObject = null;
    isStreamStarted = false;
    startBtn.innerHTML = '<span class="icon">▶</span> Start Camera';
    startBtn.onclick = startVideo;

    // Clear canvas
    const context = canvas.getContext('2d');
    context.clearRect(0, 0, canvas.width, canvas.height);

    // Reset UI
    currentEmotionEl.innerText = "Neutral";
    emotionIconEl.innerText = "😐";
    taskListEl.innerHTML = '<li class="placeholder-text">Waiting for your beautiful face...</li>';
    lastRenderedEmotion = null; // Reset render state
}

startBtn.addEventListener('click', startVideo);

// Video Play Event - Start Detection Loop
video.addEventListener('play', () => {
    const displaySize = { width: video.videoWidth || 640, height: video.videoHeight || 480 };
    // Adjust canvas to match video
    faceapi.matchDimensions(canvas, displaySize);

    setInterval(async () => {
        if (!isStreamStarted || video.paused || video.ended || isPaused) return;

        try {
            const detections = await faceapi.detectAllFaces(video, new faceapi.TinyFaceDetectorOptions())
                .withFaceLandmarks()
                .withFaceExpressions();

            const resizedDetections = faceapi.resizeResults(detections, displaySize);

            // Clear previous drawings
            const context = canvas.getContext('2d');
            context.clearRect(0, 0, canvas.width, canvas.height);

            // Draw detection box and landmarks (Optional: can comment out for cleaner UI)
            // faceapi.draw.drawDetections(canvas, resizedDetections);
            // faceapi.draw.drawFaceLandmarks(canvas, resizedDetections);
            // faceapi.draw.drawFaceExpressions(canvas, resizedDetections);

            if (resizedDetections.length > 0) {
                // Get the first face's expressions
                const expressions = resizedDetections[0].expressions;

                // Find the dominant expression
                const rawExpression = Object.keys(expressions).reduce((a, b) => expressions[a] > expressions[b] ? a : b);

                // Stabilize
                const stabilizedExpression = getStabilizedExpression(rawExpression);

                renderTasks(stabilizedExpression);
            } else {
                // No face detected - optional: clear or hold state
            }
        } catch (e) {
            console.log("Detection error:", e);
        }

    }, 100); // Check every 100ms
});

// Init
loadModels();
