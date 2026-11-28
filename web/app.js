// JJ AI Assistant HUD Controller - Real-Time Streaming Edition

const clockEl = document.getElementById('hud-clock');
const cpuValEl = document.getElementById('val-cpu');
const cpuBarEl = document.getElementById('bar-cpu');
const ramValEl = document.getElementById('val-ram');
const ramBarEl = document.getElementById('bar-ram');
const ramSubEl = document.getElementById('val-ram-sub');
const batValEl = document.getElementById('val-battery');
const batBarEl = document.getElementById('bar-battery');
const batStateEl = document.getElementById('val-bat-state');
const brightnessValEl = document.getElementById('val-brightness');
const brightnessSlider = document.getElementById('slider-brightness');
const hostEl = document.getElementById('val-hostname');
const ipEl = document.getElementById('val-ip');

const reactorCore = document.getElementById('reactor-core');
const waveform = document.getElementById('waveform');
const aiState = document.getElementById('ai-state');
const micBtn = document.getElementById('btn-mic');
const micText = document.getElementById('mic-text');
const commandForm = document.getElementById('command-form');
const commandInput = document.getElementById('command-input');
const transcriptFeed = document.getElementById('transcript-feed');

// Live Digital Clock
function updateClock() {
    const now = new Date();
    clockEl.textContent = now.toLocaleTimeString('en-US', { hour12: false });
}
setInterval(updateClock, 1000);
updateClock();

// Set AI Core State
function setState(state, customText) {
    reactorCore.classList.remove('listening', 'speaking');
    waveform.classList.remove('waveform-active');

    if (state === 'listening') {
        reactorCore.classList.add('listening');
        waveform.classList.add('waveform-active');
        aiState.textContent = customText || 'LISTENING // AUDIO RECEPTORS ACTIVE';
        micText.textContent = 'LISTENING LIVE... SPEAK NOW';
    } else if (state === 'thinking') {
        reactorCore.classList.add('listening');
        aiState.textContent = 'THINKING // EXECUTING PROTOCOL';
        micText.textContent = 'PROCESSING TASK...';
    } else if (state === 'speaking') {
        reactorCore.classList.add('speaking');
        waveform.classList.add('waveform-active');
        aiState.textContent = 'VOCALIZING // NEURAL SYNTHESIS';
        micText.textContent = 'JJ IS SPEAKING...';
    } else {
        aiState.textContent = 'STANDBY // READY FOR "HEY JJ"';
        micText.textContent = 'SAY "HEY JJ" OR PRESS SPACE';
    }
}

// Add Message to Transcript
function addTranscript(author, text) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `feed-msg ${author === 'JJ' ? 'ai-msg' : 'user-msg'}`;
    
    const authorSpan = document.createElement('span');
    authorSpan.className = 'msg-author';
    authorSpan.textContent = author;
    
    const bodyDiv = document.createElement('div');
    bodyDiv.className = 'msg-body';
    bodyDiv.textContent = text;
    
    msgDiv.appendChild(authorSpan);
    msgDiv.appendChild(bodyDiv);
    transcriptFeed.appendChild(msgDiv);
    transcriptFeed.scrollTop = transcriptFeed.scrollHeight;
}

// Execute Command in Real-Time
async function executeCommand(cmd) {
    if (!cmd || !cmd.trim()) return;
    
    addTranscript('YOU', cmd);
    setState('thinking');

    try {
        const res = await fetch('/api/command', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ command: cmd })
        });
        const data = await res.json();
        
        setState('speaking');
        addTranscript('JJ', data.reply);
        
        // Dynamic wait based on reply length, synced with telemetry
        const waitTime = Math.max(2500, Math.min(12000, data.reply.length * 65));
        setTimeout(() => {
            fetchTelemetry();
        }, waitTime);
    } catch (err) {
        setState('standby');
        addTranscript('JJ', 'Execution error encountered.');
    }
}

// Real-Time Browser Speech Recognition (Web Speech API)
let recognition = null;
let isRecognizing = false;

if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRec();
    recognition.continuous = false;
    recognition.interimResults = true;
    recognition.lang = 'en-IN';

    recognition.onstart = () => {
        isRecognizing = true;
        setState('listening');
    };

    recognition.onresult = (event) => {
        let transcript = '';
        for (let i = event.resultIndex; i < event.results.length; ++i) {
            transcript += event.results[i][0].transcript;
        }
        if (transcript) {
            setState('listening', `HEARING: "${transcript}"`);
            commandInput.value = transcript;
        }
    };

    recognition.onerror = (event) => {
        isRecognizing = false;
        console.warn('Speech recognition status:', event.error);
        if (event.error === 'no-speech' || event.error === 'aborted') {
            setState('standby');
            return;
        }
        fallbackPythonListen();
    };

    recognition.onend = () => {
        isRecognizing = false;
        const finalCmd = commandInput.value.trim();
        if (finalCmd) {
            commandInput.value = '';
            executeCommand(finalCmd);
        } else {
            setState('standby');
        }
    };
}

// Fallback to Python backend mic if Web Speech API isn't available
async function fallbackPythonListen() {
    setState('listening');
    try {
        const res = await fetch('/api/listen', { method: 'POST' });
        const data = await res.json();
        if (data.query) {
            executeCommand(data.query);
        } else {
            setState('standby');
        }
    } catch (e) {
        setState('standby');
    }
}

function startListening() {
    if (isRecognizing) return;
    if (recognition) {
        try {
            recognition.start();
        } catch (e) {
            fallbackPythonListen();
        }
    } else {
        fallbackPythonListen();
    }
}

// Mic Button & Spacebar Keybind
micBtn.addEventListener('click', startListening);
reactorCore.addEventListener('click', startListening);

window.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && document.activeElement !== commandInput) {
        e.preventDefault();
        startListening();
    }
});

// Form Submission
commandForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const query = commandInput.value.trim();
    if (query) {
        commandInput.value = '';
        executeCommand(query);
    }
});

// Matrix Quick Buttons
document.querySelectorAll('.matrix-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const cmd = btn.getAttribute('data-cmd');
        if (cmd) executeCommand(cmd);
    });
});

// Quick Action Buttons
const playPauseBtn = document.getElementById('btn-quick-playpause');
if (playPauseBtn) playPauseBtn.addEventListener('click', () => executeCommand('video pause karo'));
const fsBtn = document.getElementById('btn-quick-fullscreen');
if (fsBtn) fsBtn.addEventListener('click', () => executeCommand('full screen karo'));
document.getElementById('btn-quick-screenshot').addEventListener('click', () => executeCommand('take screenshot'));
document.getElementById('btn-quick-clean').addEventListener('click', () => executeCommand('boost ram'));
const desktopBtn = document.getElementById('btn-quick-desktop');
if (desktopBtn) desktopBtn.addEventListener('click', () => executeCommand('show desktop'));
document.getElementById('btn-quick-lock').addEventListener('click', () => executeCommand('lock laptop'));

// Brightness Slider
brightnessSlider.addEventListener('input', (e) => {
    const val = e.target.value;
    brightnessValEl.textContent = `${val}%`;
});
brightnessSlider.addEventListener('change', async (e) => {
    const val = e.target.value;
    await fetch('/api/brightness', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ level: parseInt(val) })
    });
});

// Live Telemetry Poller
async function fetchTelemetry() {
    try {
        const res = await fetch('/api/status');
        const data = await res.json();

        // CPU
        cpuValEl.textContent = `${data.cpu}%`;
        cpuBarEl.style.width = `${data.cpu}%`;

        // RAM
        ramValEl.textContent = `${data.ram}%`;
        ramBarEl.style.width = `${data.ram}%`;
        ramSubEl.textContent = `${data.ram_used_gb} GB / ${data.ram_total_gb} GB`;

        // Battery
        batValEl.textContent = `${data.battery}%`;
        batBarEl.style.width = `${data.battery}%`;
        batStateEl.textContent = data.battery_plugged ? '⚡ Charging (Plugged In)' : '🔋 On Battery Power';

        // Brightness
        if (document.activeElement !== brightnessSlider) {
            brightnessValEl.textContent = `${data.brightness}%`;
            brightnessSlider.value = data.brightness;
        }

        // Host info
        if (data.hostname) hostEl.textContent = data.hostname;
        if (data.ip) ipEl.textContent = data.ip;

        // Synchronize speaking visual state with backend audio engine
        if (data.is_speaking) {
            setState('speaking');
        } else if (reactorCore.classList.contains('speaking')) {
            setState('standby');
        }
    } catch (e) {
        // quiet
    }
}

// Initial fetch and poll every 1.5s for real-time responsiveness
fetchTelemetry();
setInterval(fetchTelemetry, 1500);
