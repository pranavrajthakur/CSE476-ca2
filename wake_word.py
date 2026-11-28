import time
import threading
import speech_recognition as sr
from config import ASSISTANT_NAME
import voice

_running = False

def listen_for_wake_word(on_wake_detected):
    global _running
    _running = True
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 320
    recognizer.dynamic_energy_threshold = True

    print(f"[*] Background Wake-Word Engine ACTIVE. Say 'Hey {ASSISTANT_NAME}' or '{ASSISTANT_NAME}' anytime!")

    while _running:
        # Avoid microphone conflicts and self-triggering while speaking or listening to commands
        if voice.is_speaking() or voice.is_mic_busy():
            time.sleep(0.3)
            continue

        try:
            with sr.Microphone() as source:
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)
            
            # Re-check after listening in case assistant started speaking during buffer
            if voice.is_speaking() or voice.is_mic_busy():
                time.sleep(0.2)
                continue

            try:
                text = recognizer.recognize_google(audio, language="en-IN").lower()
                # Check for wake words
                if any(w in text for w in ["jj", "hey jj", "jay jay", "j j", "hello jj", "sun jj"]):
                    print(f"\n[⚡ WAKE WORD DETECTED]: '{text}'")
                    voice.play_sound("activate")
                    if on_wake_detected:
                        # Non-blocking async execution
                        threading.Thread(target=on_wake_detected, daemon=True).start()
            except sr.UnknownValueError:
                pass
            except sr.RequestError:
                time.sleep(1)
        except sr.WaitTimeoutError:
            continue
        except Exception:
            time.sleep(0.4)

def start_background_wake_listener(on_wake_detected):
    t = threading.Thread(target=listen_for_wake_word, args=(on_wake_detected,), daemon=True)
    t.start()
    return t

def stop_background_wake_listener():
    global _running
    _running = False
