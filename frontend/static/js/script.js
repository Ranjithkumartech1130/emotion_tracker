const video = document.getElementById('webcam');
const canvas = document.getElementById('overlay');
const startBtn = document.getElementById('startBtn');
const loadingState = document.getElementById('loadingState');
const currentEmotionEl = document.getElementById('currentEmotion');
const emotionIconEl = document.getElementById('emotionIcon');
const taskListEl = document.getElementById('taskList');
const pauseBtn = document.getElementById('pauseBtn');

// Backend API URL - update this if backend runs on different port
const API_URL = 'http://127.0.0.1:5000';

let isStreamStarted = false;
let isPaused = false;
let detectionInterval = null;

// Pause/Resume Logic
pauseBtn.addEventListener('click', () => {
    isPaused = !isPaused;
    if (isPaused) {
        pauseBtn.innerHTML = '<span class="icon">▶</span> Resume Detection';
        pauseBtn.style.background = 'linear-gradient(90deg, #11998e, #38ef7d)';
    } else {
        pauseBtn.innerHTML = '<span class="icon">⏸</span> Pause Detection';
        pauseBtn.style.background = '';
    }
});

// Start Video Stream
async function startVideo() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: {} });
        video.srcObject = stream;
        isStreamStarted = true;
        startBtn.innerHTML = '<span class="icon">⏹</span> Stop Camera';
        startBtn.onclick = stopVideo;
        pauseBtn.disabled = false;

        // Start detection loop
        startDetection();
    } catch (err) {
        console.error("Error accessing webcam:", err);
        alert("Could not access webcam. Please allow camera permissions.");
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
    pauseBtn.disabled = true;

    // Stop detection
    if (detectionInterval) {
        clearInterval(detectionInterval);
        detectionInterval = null;
    }

    // Clear canvas
    const context = canvas.getContext('2d');
    context.clearRect(0, 0, canvas.width, canvas.height);

    // Reset UI
    currentEmotionEl.innerText = "Neutral";
    emotionIconEl.innerText = "😐";
    taskListEl.innerHTML = '<li class="placeholder-text">Waiting for your beautiful face...</li>';
}

startBtn.addEventListener('click', startVideo);

// Detection Loop - Send frames to backend
function startDetection() {
    detectionInterval = setInterval(async () => {
        if (!isStreamStarted || video.paused || video.ended || isPaused) return;

        try {
            // Show loading state
            loadingState.classList.remove('hidden');

            // Capture frame from video
            const tempCanvas = document.createElement('canvas');
            tempCanvas.width = video.videoWidth;
            tempCanvas.height = video.videoHeight;
            const ctx = tempCanvas.getContext('2d');
            ctx.drawImage(video, 0, 0);

            // Convert to base64
            const imageData = tempCanvas.toDataURL('image/jpeg', 0.8);

            // Send to backend
            const response = await fetch(`${API_URL}/analyze`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ image: imageData })
            });

            const result = await response.json();

            // Hide loading state
            loadingState.classList.add('hidden');

            if (result.emotion) {
                updateUI(result.emotion, result.icon, result.tasks);
            }

        } catch (e) {
            console.log("Detection error:", e);
            loadingState.classList.add('hidden');
        }
    }, 2000); // Check every 2 seconds (ML processing takes time)
}

// Update UI with results
let lastRenderedEmotion = null;

function updateUI(emotion, icon, tasks) {
    // Prevent re-rendering if it's the same emotion
    if (lastRenderedEmotion === emotion) return;
    lastRenderedEmotion = emotion;

    currentEmotionEl.innerText = emotion.charAt(0).toUpperCase() + emotion.slice(1);
    emotionIconEl.innerText = icon;

    // Clear list
    taskListEl.innerHTML = '';

    // Create list items
    tasks.forEach((taskText) => {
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
