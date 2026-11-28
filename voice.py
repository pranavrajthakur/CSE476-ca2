import os
import sys
import asyncio
import hashlib
import time
import threading
import speech_recognition as sr
import pyttsx3
import pygame
from config import NEURAL_VOICE, VOICE_RATE, VOICE_PITCH, OFFLINE_VOICE_INDEX, AUDIO_CACHE_DIR, ASSISTANT_NAME, BASE_DIR

_pyttsx3_engine = None
_pygame_inited = False
_sounds = {}
_speech_lock = threading.Lock()
_mic_lock = threading.Lock()
_is_speaking = False
_is_mic_active = False

def is_speaking() -> bool:
    """Returns True if JJ is actively vocalizing audio."""
    global _is_speaking
    return _is_speaking

def is_mic_busy() -> bool:
    """Returns True if the microphone is currently active in command listening."""
    global _is_mic_active
    return _is_mic_active

def init_audio():
    """Initializes Pygame mixer safely with optimal audio buffer settings."""
    global _pygame_inited, _sounds
    if not _pygame_inited:
        try:
            try:
                pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
            except Exception:
                pass
            pygame.mixer.init()
            _pygame_inited = True
            
            # Load sci-fi sound effects safely
            sound_dir = os.path.join(BASE_DIR, "sounds")
            for s_name in ["activate", "deactivate", "success"]:
                path = os.path.join(sound_dir, f"{s_name}.wav")
                if os.path.exists(path):
                    try:
                        _sounds[s_name] = pygame.mixer.Sound(path)
                    except Exception:
                        pass
        except Exception as e:
            print(f"[Audio Init Warning]: {e}")
            _pygame_inited = False

def play_sound(sound_name: str):
    """Plays sci-fi sound effects safely without blocking."""
    init_audio()
    if sound_name in _sounds:
        try:
            _sounds[sound_name].play()
        except Exception:
            pass

def get_pyttsx3_engine():
    """Initializes offline pyttsx3 fallback voice."""
    global _pyttsx3_engine
    if _pyttsx3_engine is None:
        try:
            _pyttsx3_engine = pyttsx3.init()
            voices = _pyttsx3_engine.getProperty('voices')
            if voices and len(voices) > OFFLINE_VOICE_INDEX:
                _pyttsx3_engine.setProperty('voice', voices[OFFLINE_VOICE_INDEX].id)
            _pyttsx3_engine.setProperty('rate', 185)
        except Exception as e:
            print(f"[Offline Voice Notice]: {e}")
            _pyttsx3_engine = None
    return _pyttsx3_engine

def speak_offline(text: str):
    """Speaks using Windows SAPI offline voice."""
    engine = get_pyttsx3_engine()
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"[Offline TTS Error]: {e}")

def synthesize_edge_tts_sync(text: str, output_file: str) -> bool:
    """Synthesizes high-fidelity neural voice using Edge-TTS in an isolated event loop."""
    try:
        import edge_tts
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        communicate = edge_tts.Communicate(text, NEURAL_VOICE, rate=VOICE_RATE, pitch=VOICE_PITCH)
        loop.run_until_complete(communicate.save(output_file))
        loop.close()
        return True
    except Exception as e:
        return False

def speak(text: str):
    """Speaks aloud using realistic Neural TTS, with thread safety and offline fallback."""
    global _is_speaking
    if not text or not text.strip():
        return

    clean_text = text.replace("*", "").replace("#", "").replace("`", "").strip()
    print(f"\n[{ASSISTANT_NAME}]: {clean_text}")

    with _speech_lock:
        _is_speaking = True
        try:
            init_audio()
            
            # Hash text to cache audio files
            text_hash = hashlib.md5(clean_text.encode('utf-8', errors='ignore')).hexdigest()[:12]
            audio_path = os.path.join(AUDIO_CACHE_DIR, f"speech_{text_hash}.mp3")

            success = False
            # Synthesize if not cached or file is 0 bytes
            if not os.path.exists(audio_path) or os.path.getsize(audio_path) < 100:
                synthesize_edge_tts_sync(clean_text, audio_path)

            if os.path.exists(audio_path) and os.path.getsize(audio_path) > 100:
                try:
                    pygame.mixer.music.load(audio_path)
                    pygame.mixer.music.play()
                    while pygame.mixer.music.get_busy():
                        time.sleep(0.03)
                    time.sleep(0.08)
                    pygame.mixer.music.stop()
                    pygame.mixer.music.unload()
                    success = True
                except Exception:
                    success = False

            if not success:
                # Fallback to offline pyttsx3 voice
                speak_offline(clean_text)
        finally:
            _is_speaking = False

def listen(timeout=5, phrase_time_limit=8) -> str:
    """Listens for user voice command with thread-safe mic locking and ambient noise tuning."""
    global _is_mic_active
    
    with _mic_lock:
        _is_mic_active = True
        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 300
        recognizer.dynamic_energy_threshold = True

        try:
            with sr.Microphone() as source:
                print(f"[{ASSISTANT_NAME} is listening...]")
                recognizer.adjust_for_ambient_noise(source, duration=0.35)
                audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)

            query = recognizer.recognize_google(audio, language="en-IN")
            print(f"[User Voice]: {query}")
            return query.strip()
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except Exception as e:
            return ""
        finally:
            _is_mic_active = False
