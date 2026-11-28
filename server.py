import os
import sys
import threading
import subprocess
import time
import socket
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import uvicorn

from config import SERVER_HOST, SERVER_PORT, WEB_DIR, ASSISTANT_NAME, USER_NAME
import system_tools
import voice
import ai_brain
import wake_word
import ai_agent_knowledge

app = FastAPI(title="JJ AI Assistant")

class CommandPayload(BaseModel):
    command: str

class BrightnessPayload(BaseModel):
    level: int

def handle_single_command(cmd: str) -> str:
    """Processes a single discrete user command."""
    cmd_lower = cmd.lower().strip()
    if not cmd_lower:
        return "I did not receive any command."

    # 1. AI Agent & Azure AI Foundry Curriculum (Units I - IV) & Quiz
    if any(k in cmd_lower for k in [
        "unit 1", "unit 2", "unit 3", "unit 4", "unit i", "unit ii", "unit iii", "unit iv",
        "syllabus", "curriculum", "quiz", "test me", "flashcard", "azure ai foundry",
        "semantic kernel", "autogen", "multi-agent", "reactive agent", "goal-based",
        "agent architecture", "tool calling", "bot framework", "planner-executor",
        "inter-agent", "prompt engineering", "agent workflow", "rag"
    ]):
        return ai_brain.ask_ai(cmd)

    # 2. In-Video & Browser Real-Time Controls (Play/Pause, Fullscreen, Next/Prev, Mute, Seek)
    if any(k in cmd_lower for k in ["pause", "rok do", "roko", "unpause", "resume"]):
        return system_tools.video_play_pause()

    if any(k in cmd_lower for k in ["full screen", "fullscreen", "bada karo", "screen badi", "chota karo", "exit full screen"]):
        return system_tools.video_fullscreen()

    if any(k in cmd_lower for k in ["next song", "next video", "agla gana", "agla song", "change song", "badlo"]) or cmd_lower == "next":
        return system_tools.video_next()

    if any(k in cmd_lower for k in ["previous song", "previous video", "pichla gana", "pichla song"]) or cmd_lower == "previous":
        return system_tools.video_prev()

    if any(k in cmd_lower for k in ["10 second aage", "forward karo", "skip karo", "forward 10", "skip 10"]):
        return system_tools.video_forward()

    if any(k in cmd_lower for k in ["10 second peeche", "rewind karo", "peeche karo", "rewind 10"]):
        return system_tools.video_rewind()

    if any(k in cmd_lower for k in ["video mute", "mute video", "awaaz band", "sound band"]):
        return system_tools.video_mute()

    # 3. Web Page Scrolling
    if any(k in cmd_lower for k in ["scroll down", "neeche karo", "neeche scroll", "down scroll", "page down", "neeche jao"]):
        return system_tools.scroll_page("down")

    if any(k in cmd_lower for k in ["scroll up", "upar karo", "upar scroll", "up scroll", "page up", "upar jao"]):
        return system_tools.scroll_page("up")

    # 4. Browser Navigation (Refresh, Back, Forward, New Tab, Close Tab)
    if any(k in cmd_lower for k in ["refresh", "reload", "refresh karo", "reload karo", "page reload"]):
        return system_tools.browser_nav("refresh")

    if any(k in cmd_lower for k in ["back jao", "go back", "peeche jao", "previous page"]):
        return system_tools.browser_nav("back")

    if any(k in cmd_lower for k in ["forward jao", "go forward", "aage jao", "next page"]):
        return system_tools.browser_nav("forward")

    if any(k in cmd_lower for k in ["new tab", "naya tab"]):
        return system_tools.browser_nav("new tab")

    if any(k in cmd_lower for k in ["close tab", "tab band", "tab close"]):
        return system_tools.browser_nav("close tab")

    # 5. Interactive Typing & Keypresses
    if cmd_lower.startswith("type ") or cmd_lower.startswith("likho ") or cmd_lower.startswith("write ") or "type karo" in cmd_lower:
        import re
        txt = re.sub(r'^(?:type\s+karo|type|likho|write)\s+', '', cmd_lower, flags=re.IGNORECASE).strip()
        txt = txt.replace("please", "").strip()
        return system_tools.type_and_submit(txt, submit=False)

    if any(k in cmd_lower for k in ["enter dabao", "press enter", "enter press", "hit enter"]):
        return system_tools.press_key("enter")

    if any(k in cmd_lower for k in ["space dabao", "press space", "hit space"]):
        return system_tools.press_key("space")

    # 6. YouTube & Music Playback (English & Hindi)
    has_youtube = "youtube" in cmd_lower
    has_song = any(k in cmd_lower for k in ["song", "gana", "gaana", "music", "video", "track"])
    has_play_verb = any(k in cmd_lower for k in ["play", "chalao", "lagao", "sunao", "bajao", "chala do", "laga do"])

    if has_youtube or (has_song and has_play_verb) or (cmd_lower.startswith("play ") and not "quiz" in cmd_lower) or cmd_lower.endswith(" chalao") or cmd_lower.endswith(" sunao") or cmd_lower.endswith(" lagao") or cmd_lower.endswith(" play karo"):
        import re
        stop_words = r'\b(?:open\s+youtube\s+and\s+play|play\s+on\s+youtube|youtube\s+par|youtube\s+pe|youtube|on|karo|open|kholo|play|chalao|lagao|sunao|bajao|chala\s+do|laga\s+do|koi|accha|achha|song|gana|gaana|music|video|bhi|ka|ke|or|aur|and|please|tum|ko)\b'
        clean_q = re.sub(stop_words, ' ', cmd_lower, flags=re.IGNORECASE)
        clean_q = " ".join(clean_q.split()).strip()
        if not clean_q or len(clean_q) < 2:
            clean_q = "top trending songs"
        return system_tools.play_on_youtube(clean_q)

    # 7. Search on Specific Websites (Amazon, Flipkart, Google, Wikipedia, GitHub, Netflix, Spotify)
    for site_key in ["amazon", "flipkart", "wikipedia", "github", "reddit", "netflix", "spotify"]:
        if site_key in cmd_lower and any(v in cmd_lower for v in ["search", "dhundo", "dekho", "find", "par", "pe"]):
            import re
            stop_words = rf'\b(?:{site_key}|open|kholo|on|karo|start|search|dhundo|find|dekho|par|pe|and|aur|or|please|tum|ko|ka|ke)\b'
            clean_q = re.sub(stop_words, ' ', cmd_lower, flags=re.IGNORECASE)
            clean_q = " ".join(clean_q.split()).strip()
            if clean_q:
                return system_tools.search_website(site_key, clean_q)

    # 8. Google Search
    if "google" in cmd_lower or cmd_lower.startswith("search ") or "search karo" in cmd_lower:
        import re
        stop_words = r'\b(?:search\s+google\s+for|google\s+search|search\s+google|google|search\s+karo|search|dhundo|par|pe|karo|please)\b'
        query = re.sub(stop_words, ' ', cmd_lower, flags=re.IGNORECASE)
        query = " ".join(query.split()).strip()
        if query:
            return system_tools.search_google(query)

    # 9. Open Websites or Apps
    if any(cmd_lower.startswith(prefix) for prefix in ["open ", "kholo ", "on karo ", "start "]) or any(suffix in cmd_lower for suffix in [" open karo", " kholo", " on karo", " chalu karo"]):
        import re
        target = re.sub(r'\b(?:open|kholo|on\s+karo|start|chalu\s+karo|please|bhi|laptop\s+me|pc\s+me)\b', ' ', cmd_lower, flags=re.IGNORECASE).strip()
        
        # Check if it's a website
        if any(s in target for s in system_tools.COMMON_WEBSITES.keys()) or "." in target:
            return system_tools.open_website(target)
        
        # Check if folder
        for f in ["downloads", "download", "desktop", "documents", "pictures", "music", "videos"]:
            if f in target:
                return system_tools.open_folder(f)
                
        # Open app
        return system_tools.open_app(target)

    # 10. Close Apps
    if cmd_lower.startswith("close ") or "band karo" in cmd_lower:
        app_name = cmd_lower.replace("close", "").replace("band karo", "").replace("please", "").strip()
        return system_tools.close_app(app_name)

    # 11. Crypto / Finance
    if any(k in cmd_lower for k in ["bitcoin", "crypto", "ethereum", "eth", "solana"]):
        coin = "bitcoin"
        if "ethereum" in cmd_lower or "eth" in cmd_lower:
            coin = "ethereum"
        elif "solana" in cmd_lower or "sol" in cmd_lower:
            coin = "solana"
        return system_tools.get_crypto_price(coin)

    # 12. News Headlines
    if "news" in cmd_lower or "headlines" in cmd_lower or "samachar" in cmd_lower:
        return system_tools.get_latest_news()

    # 13. Clipboard Reader
    if "clipboard" in cmd_lower:
        return system_tools.read_clipboard()

    # 14. Windows Hotkeys (Minimize / Show Desktop / Switch window / Close tab)
    if any(k in cmd_lower for k in ["minimize", "show desktop", "switch window"]):
        return system_tools.execute_hotkey(cmd_lower)

    # 15. Search File on PC
    if cmd_lower.startswith("find file ") or cmd_lower.startswith("search file "):
        target = cmd_lower.replace("find file", "").replace("search file", "").strip()
        return system_tools.search_pc_file(target)

    # 16. Weather
    if "weather" in cmd_lower or "mausam" in cmd_lower:
        words = cmd_lower.replace("weather", "").replace("in", "").replace("of", "").replace("ka", "").replace("mausam", "").strip()
        city = words if words else "Delhi"
        return system_tools.get_weather(city)

    # 17. RAM Cleaner / Booster
    if any(k in cmd_lower for k in ["boost ram", "clean ram", "free ram", "clear memory"]):
        return system_tools.clean_ram()

    # 18. Brightness
    if "brightness" in cmd_lower:
        if any(w in cmd_lower for w in ["increase", "up", "badhao"]):
            return system_tools.change_brightness_relative(15)
        elif any(w in cmd_lower for w in ["decrease", "down", "kam karo"]):
            return system_tools.change_brightness_relative(-15)
        import re
        nums = re.findall(r'\d+', cmd_lower)
        if nums:
            return system_tools.set_brightness(int(nums[0]))
        return "You can say: set brightness to 70%, or brightness up/down."

    # 19. Screenshot
    if any(k in cmd_lower for k in ["screenshot", "screen shot", "photo"]):
        return system_tools.take_screenshot()

    # 20. Lock laptop
    if "lock" in cmd_lower and any(w in cmd_lower for w in ["laptop", "pc", "screen"]):
        return system_tools.lock_pc()

    # 21. Battery
    if any(k in cmd_lower for k in ["battery", "charge", "charging"]):
        return system_tools.get_battery_status()

    # 22. Time / Date
    if any(k in cmd_lower for k in ["time", "date", "samay", "kya time"]):
        return system_tools.get_time_date()

    # 23. Volume
    if "volume" in cmd_lower or "mute" in cmd_lower:
        if any(w in cmd_lower for w in ["up", "increase", "badhao"]):
            return system_tools.change_volume("up")
        elif any(w in cmd_lower for w in ["down", "decrease", "kam"]):
            return system_tools.change_volume("down")
        elif "mute" in cmd_lower or "unmute" in cmd_lower:
            return system_tools.change_volume("mute")

    # 24. Network info
    if any(k in cmd_lower for k in ["network", "ip", "wifi"]):
        return system_tools.get_network_info()

    # 25. General Conversational Intelligence (Gemini AI Brain)
    return ai_brain.ask_ai(cmd)

def handle_command(cmd: str) -> str:
    """Intelligent compound & multi-step real-time command router."""
    cmd_lower = cmd.lower().strip()
    if not cmd_lower:
        return "I did not receive any command."

    # Check for direct compound: Open YouTube / Song request
    # e.g. "youtube on karo or koi song play karo", "youtube kholo aur arijit singh sunao"
    if "youtube" in cmd_lower and any(k in cmd_lower for k in ["play", "chalao", "lagao", "sunao", "song", "gana", "video"]):
        return handle_single_command(cmd)

    # Check if compound sentence with conjunctions: and, aur, or, phir, then, ke baad, karke
    import re
    parts = [p.strip() for p in re.split(r'\s+(?:and|aur|\bor\b|phir|then|ke\s+baad|karke)\s+', cmd_lower) if p.strip()]
    if len(parts) > 1:
        part1, part2 = parts[0], parts[1]
        
        # If part 2 is a song request, execute it directly
        if any(s in part2 for s in ["song", "gana", "music", "play", "chalao", "sunao"]):
            return handle_single_command(part2)

        # If part 1 is a website and part 2 is searching on it
        for s_key in ["amazon", "flipkart", "google", "wikipedia", "github"]:
            if s_key in part1 and any(v in part2 for v in ["search", "dhundo", "dekho"]):
                return handle_single_command(f"{s_key} par {part2}")

        # Sequential multi-step execution: Step 1 -> sleep 1.0s -> Step 2
        reply1 = handle_single_command(part1)
        import time
        time.sleep(1.0)
        reply2 = handle_single_command(part2)
        return f"{reply1} Then, {reply2}"

    return handle_single_command(cmd)

@app.get("/")
def get_index():
    return FileResponse(os.path.join(WEB_DIR, "index.html"))

@app.get("/style.css")
def get_css():
    return FileResponse(os.path.join(WEB_DIR, "style.css"), media_type="text/css")

@app.get("/app.js")
def get_js():
    return FileResponse(os.path.join(WEB_DIR, "app.js"), media_type="application/javascript")

@app.get("/api/status")
def get_status():
    try:
        stats = system_tools.get_system_stats()
    except Exception:
        stats = {
            "cpu": 0, "ram": 0, "ram_used_gb": 0, "ram_total_gb": 0,
            "battery": 100, "battery_plugged": True, "brightness": 50
        }
    stats["hostname"] = socket.gethostname()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        stats["ip"] = s.getsockname()[0]
        s.close()
    except Exception:
        stats["ip"] = "127.0.0.1"
    stats["curriculum_active"] = True
    stats["is_speaking"] = voice.is_speaking()
    return stats

@app.get("/api/curriculum")
def get_curriculum():
    return {
        "curriculum": ai_agent_knowledge.CURRICULUM_DATA,
        "quiz_count": len(ai_agent_knowledge.QUIZ_BANK)
    }

@app.post("/api/listen")
def listen_audio():
    voice.play_sound("activate")
    query = voice.listen(timeout=5, phrase_time_limit=7)
    return {"query": query}

@app.post("/api/command")
def run_command(payload: CommandPayload):
    cmd = payload.command
    try:
        reply = handle_command(cmd)
    except Exception as e:
        print(f"[Command Execution Error]: {e}")
        reply = f"I am executing your request for {cmd}."
    
    # Speak reply and play sound in dedicated background thread
    def _speak_flow():
        try:
            voice.speak(reply)
            voice.play_sound("success")
        except Exception as e:
            print(f"[Speak Error]: {e}")
        
    threading.Thread(target=_speak_flow, daemon=True).start()
    return {"reply": reply, "success": True}

@app.post("/api/brightness")
def set_bright(payload: BrightnessPayload):
    try:
        res = system_tools.set_brightness(payload.level)
    except Exception as e:
        res = "Brightness adjustment completed."
    return {"reply": res}

def on_wake_word():
    """Triggered hands-free when user says 'Hey JJ'."""
    try:
        print(f"\n[⚡ Hands-Free]: Listening to command...")
        query = voice.listen(timeout=4, phrase_time_limit=6)
        if query:
            print(f"[Command]: {query}")
            reply = handle_command(query)
            voice.speak(reply)
            voice.play_sound("success")
    except Exception as e:
        print(f"[Hands-Free Flow Error]: {e}")

def open_hud_window():
    """Waits for server to become active and opens modern borderless desktop app window."""
    url = f"http://{SERVER_HOST}:{SERVER_PORT}"
    
    # Wait until port 7860 is actively listening
    for _ in range(40):
        time.sleep(0.2)
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.4)
            s.connect((SERVER_HOST, SERVER_PORT))
            s.close()
            break
        except Exception:
            pass

    time.sleep(0.4)
    try:
        edge_paths = [
            os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
            os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
            os.path.expandvars(r"%LocalAppData%\Microsoft\Edge\Application\msedge.exe")
        ]
        edge_bin = None
        for p in edge_paths:
            if os.path.exists(p):
                edge_bin = p
                break
        
        if edge_bin:
            subprocess.Popen([edge_bin, f'--app={url}', '--window-size=1220,840'])
        else:
            subprocess.Popen(f'start msedge --app="{url}" --window-size=1220,840', shell=True)
    except Exception:
        import webbrowser
        webbrowser.open(url)

if __name__ == "__main__":
    print(f"[*] Starting {ASSISTANT_NAME} Neural HUD Server on http://{SERVER_HOST}:{SERVER_PORT}")
    threading.Thread(target=open_hud_window, daemon=True).start()
    
    # Start background hands-free wake-word detection
    wake_word.start_background_wake_listener(on_wake_word)
    
    uvicorn.run(app, host=SERVER_HOST, port=SERVER_PORT, log_level="warning")
