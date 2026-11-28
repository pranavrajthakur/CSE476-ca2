import os

# Assistant Identity
ASSISTANT_NAME = "JJ"
USER_NAME = "Sir"

# Voice Settings
# Edge-TTS Neural Voices:
# 'en-GB-RyanNeural' (Jarvis British Voice)
# 'en-IN-PrabhatNeural' (Indian English Male)
# 'en-US-ChristopherNeural' (US Male Studio)
# 'en-IN-NeerjaNeural' (Indian English Female)
NEURAL_VOICE = "en-GB-RyanNeural"
VOICE_RATE = "+0%"
VOICE_PITCH = "+0Hz"

# Offline pyttsx3 fallback voice index (0 for David, 1 for Zira)
OFFLINE_VOICE_INDEX = 0

# Gemini API Key (Optional for infinite knowledge; assistant works with full PC tools even without this)
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

# Server Settings
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 7860

# Directory Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
AUDIO_CACHE_DIR = os.path.join(BASE_DIR, "cache")
WEB_DIR = os.path.join(BASE_DIR, "web")

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(AUDIO_CACHE_DIR, exist_ok=True)
os.makedirs(WEB_DIR, exist_ok=True)
