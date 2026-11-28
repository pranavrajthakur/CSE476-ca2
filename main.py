import os
import sys
import subprocess
import threading
import time
from config import ASSISTANT_NAME, USER_NAME, SERVER_HOST, SERVER_PORT
import voice
import server
import wake_word
import uvicorn

def main():
    print("=" * 65)
    print(f"   ⚡ {ASSISTANT_NAME} - ADVANCED NEURAL AI AGENT v3.0 (GOD TIER) ⚡   ")
    print("=" * 65)
    print("  [+] Studio Neural Voice (Edge-TTS): ONLINE")
    print("  [+] Hardware Telemetry Engine: ACTIVE")
    print("  [+] AI Agents & Azure Foundry Curriculum (Units I-IV): TRAINED & ACTIVE")
    print("  [+] Sci-Fi Sound FX Synthesis: LOADED")
    print("  [+] Continuous Wake-Word Detection: ACTIVE ('Hey JJ' / 'JJ')")
    print("  [+] Holographic Arc Reactor HUD: READY")
    print(f"  [+] HUD URL: http://{SERVER_HOST}:{SERVER_PORT}")
    print("=" * 65)

    # Non-blocking Startup Chime & Welcome Speech
    def _welcome_flow():
        voice.play_sound("activate")
        voice.speak(f"Greetings {USER_NAME}. I am {ASSISTANT_NAME}. All neural systems and AI Agent curriculum models for Units 1 through 4 are online. Say 'Hey {ASSISTANT_NAME}' anytime.")

    threading.Thread(target=_welcome_flow, daemon=True).start()

    # Start Edge HUD App Window (Waits for port to become ready)
    threading.Thread(target=server.open_hud_window, daemon=True).start()

    # Start Hands-Free Wake-Word Listener Thread
    wake_word.start_background_wake_listener(server.on_wake_word)

    # Run Server immediately
    try:
        uvicorn.run(server.app, host=SERVER_HOST, port=SERVER_PORT, log_level="warning")
    except KeyboardInterrupt:
        print(f"\n[{ASSISTANT_NAME}]: Systems shutting down. Goodbye {USER_NAME}!")

if __name__ == "__main__":
    main()
