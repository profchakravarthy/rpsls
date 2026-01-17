const video = document.getElementById('webcam');
const canvas = document.getElementById('snapshot');
const startBtn = document.getElementById('start-btn');
const countdownOverlay = document.getElementById('countdown-overlay');
const countdownText = document.getElementById('countdown-text');
const resultsArea = document.getElementById('results-area');
const outcomeMessage = document.getElementById('outcome-message');
const userMoveDisplay = document.getElementById('user-move');
const cpuMoveDisplay = document.getElementById('cpu-move');
const winnerText = document.getElementById('winner-text');
const reasonText = document.getElementById('reason-text');

let stream = null;

// Initialize Camera
async function initCamera() {
    try {
        stream = await navigator.mediaDevices.getUserMedia({ video: true });
        video.srcObject = stream;
    } catch (err) {
        console.error("Error accessing camera:", err);
        alert("Camera access is required to play!");
    }
}

// Speak text using Web Speech API
function speak(text) {
    if ('speechSynthesis' in window) {
        const utterance = new SpeechSynthesisUtterance(text);
        // Select a voice if possible (optional preference for English)
        const voices = window.speechSynthesis.getVoices();
        // Just use default for simplicity, setting rate/pitch
        utterance.rate = 1;
        utterance.pitch = 1;
        window.speechSynthesis.speak(utterance);
    }
}

// Capture frame and send to backend
async function captureAndSend() {
    const context = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);

    // Get base64 data
    const imageData = canvas.toDataURL('image/jpeg');

    // Show "Analyzing..." state
    startBtn.disabled = true;
    startBtn.textContent = "Analyzing...";

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ image: imageData })
        });

        const data = await response.json();

        if (data.error) {
            alert("Error: " + data.error);
            resetGame();
            return;
        }

        displayResults(data);

    } catch (err) {
        console.error("Error calling backend:", err);
        alert("Failed to analyze image.");
        resetGame();
    }
}

function displayResults(data) {
    resultsArea.classList.remove('hidden');
    outcomeMessage.classList.remove('hidden');

    userMoveDisplay.textContent = data.user_move;
    cpuMoveDisplay.textContent = data.computer_move;

    reasonText.textContent = data.message;

    if (data.winner === "Draw") {
        winnerText.textContent = "IT'S A DRAW!";
        speak(`It's a draw! Both chose ${data.user_move}.`);
    } else if (data.winner === "User") {
        winnerText.textContent = "YOU WIN!";
        speak(`You win! ${data.message}`);
    } else if (data.winner === "Computer") {
        winnerText.textContent = "CPU WINS!";
        speak(`Computer wins! ${data.message}`);
    } else {
        winnerText.textContent = "TRY AGAIN";
        speak(data.message);
    }

    resetGame();
}

function resetGame() {
    startBtn.disabled = false;
    startBtn.textContent = "START BATTLE";
}

function startGame() {
    // Hide previous results
    resultsArea.classList.add('hidden');
    outcomeMessage.classList.add('hidden');

    startBtn.disabled = true;

    let count = 3;
    countdownOverlay.classList.remove('hidden');
    countdownText.textContent = count;
    speak(count.toString()); // Speak 3

    const interval = setInterval(() => {
        count--;
        if (count > 0) {
            countdownText.textContent = count;
            speak(count.toString());
        } else {
            clearInterval(interval);
            countdownText.textContent = "GO!";
            speak("Show!"); // "Go" or "Show"

            // Brief delay to allow user to stabilize hand on "GO"
            setTimeout(() => {
                countdownOverlay.classList.add('hidden');
                captureAndSend();
            }, 500);
        }
    }, 1000);
}

startBtn.addEventListener('click', startGame);

// Initialize interaction
window.addEventListener('load', initCamera);
// Pre-load voices
window.speechSynthesis.getVoices();
