import os
import subprocess
import webbrowser
import datetime
import urllib.parse
import ctypes
import socket
import psutil
import pyautogui
import pyperclip
import requests
import feedparser

# Configure PyAutoGUI safely
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.05
try:
    import screen_brightness_control as sbc
except Exception:
    sbc = None
from config import SCREENSHOTS_DIR

COMMON_APPS = {
    "chrome": "start chrome",
    "google chrome": "start chrome",
    "edge": "start msedge",
    "microsoft edge": "start msedge",
    "browser": "start msedge",
    "notepad": "notepad",
    "calculator": "calc",
    "calc": "calc",
    "vs code": "code",
    "vscode": "code",
    "code": "code",
    "visual studio code": "code",
    "file explorer": "explorer",
    "files": "explorer",
    "explorer": "explorer",
    "cmd": "start cmd",
    "command prompt": "start cmd",
    "terminal": "start wt",
    "powershell": "start powershell",
    "task manager": "taskmgr",
    "taskmanager": "taskmgr",
    "settings": "start ms-settings:",
    "camera": "start microsoft.windows.camera:",
    "paint": "mspaint",
    "spotify": "start spotify:",
    "whatsapp": "start whatsapp:",
    "word": "start winword",
    "excel": "start excel",
    "powerpoint": "start powerpnt"
}

COMMON_WEBSITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "instagram": "https://www.instagram.com",
    "facebook": "https://www.facebook.com",
    "twitter": "https://x.com",
    "x": "https://x.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "gemini": "https://gemini.google.com",
    "netflix": "https://www.netflix.com",
    "hotstar": "https://www.hotstar.com",
    "spotify": "https://open.spotify.com",
    "gmail": "https://mail.google.com",
    "whatsapp": "https://web.whatsapp.com",
    "linkedin": "https://www.linkedin.com",
    "reddit": "https://www.reddit.com",
    "wikipedia": "https://www.wikipedia.org"
}

WEBSITE_SEARCH_URLS = {
    "amazon": "https://www.amazon.in/s?k={q}",
    "flipkart": "https://www.flipkart.com/search?q={q}",
    "google": "https://www.google.com/search?q={q}",
    "wikipedia": "https://en.wikipedia.org/wiki/Special:Search?search={q}",
    "github": "https://github.com/search?q={q}",
    "reddit": "https://www.reddit.com/search/?q={q}",
    "youtube": "https://www.youtube.com/results?search_query={q}",
    "twitter": "https://x.com/search?q={q}",
    "x": "https://x.com/search?q={q}",
    "netflix": "https://www.netflix.com/search?q={q}",
    "spotify": "https://open.spotify.com/search/{q}"
}

PROCESS_NAMES = {
    "chrome": "chrome.exe",
    "notepad": "notepad.exe",
    "calculator": "CalculatorApp.exe",
    "spotify": "Spotify.exe",
    "code": "Code.exe",
    "edge": "msedge.exe",
    "paint": "mspaint.exe"
}

USER_FOLDERS = {
    "downloads": os.path.expanduser("~/Downloads"),
    "download": os.path.expanduser("~/Downloads"),
    "desktop": os.path.expanduser("~/Desktop"),
    "documents": os.path.expanduser("~/Documents"),
    "pictures": os.path.expanduser("~/Pictures"),
    "music": os.path.expanduser("~/Music"),
    "videos": os.path.expanduser("~/Videos")
}

def open_folder(name: str) -> str:
    """Opens special user directories."""
    name_clean = name.lower().strip()
    for folder_key, path in USER_FOLDERS.items():
        if folder_key in name_clean and os.path.exists(path):
            os.startfile(path)
            return f"Opening your {folder_key.title()} folder."
    return f"Could not locate folder {name}."

def search_pc_file(filename: str) -> str:
    """Searches Desktop and Downloads for a file and opens it if found."""
    clean_name = filename.lower().strip()
    search_dirs = [os.path.expanduser("~/Desktop"), os.path.expanduser("~/Downloads"), os.path.expanduser("~/Documents")]
    
    matches = []
    for s_dir in search_dirs:
        if not os.path.exists(s_dir):
            continue
        try:
            for item in os.listdir(s_dir):
                if clean_name in item.lower():
                    matches.append(os.path.join(s_dir, item))
        except Exception:
            pass

    if matches:
        target = matches[0]
        try:
            os.startfile(target)
            return f"Found and opening: {os.path.basename(target)}."
        except Exception as e:
            return f"Found {os.path.basename(target)} but could not open it: {e}"
    return f"No files matching '{filename}' were found in Desktop or Downloads."

def open_app(name: str) -> str:
    """Opens a local application."""
    name_clean = name.lower().strip()
    for app_key, cmd in COMMON_APPS.items():
        if app_key in name_clean:
            try:
                subprocess.Popen(cmd, shell=True)
                return f"Opening {app_key.title()}."
            except Exception as e:
                return f"Failed to open {app_key}: {e}"
    
    # Generic fallback
    try:
        subprocess.Popen(f"start {name_clean}", shell=True)
        return f"Attempting to launch {name_clean}."
    except Exception as e:
        return f"Sorry, I couldn't find or open {name}."

def close_app(name: str) -> str:
    """Closes an open application."""
    name_clean = name.lower().strip()
    for app_key, proc in PROCESS_NAMES.items():
        if app_key in name_clean:
            os.system(f"taskkill /f /im {proc} >nul 2>&1")
            return f"Closed {app_key.title()}."
    return f"I could not close {name}. Make sure the process name is known."

def open_website(site: str) -> str:
    """Opens a website in default browser."""
    clean = site.lower().strip()
    for s_name, url in COMMON_WEBSITES.items():
        if s_name in clean:
            webbrowser.open(url)
            return f"Opening {s_name.title()}."
    if "." in clean:
        url = clean if clean.startswith("http") else f"https://{clean}"
        webbrowser.open(url)
        return f"Opening {clean}."
    webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote_plus(clean)}")
    return f"Searching and opening {clean}."

def search_website(site: str, query: str) -> str:
    """Searches a specific website directly."""
    site_clean = site.lower().strip()
    q_clean = urllib.parse.quote_plus(query.strip())
    for s_name, url_template in WEBSITE_SEARCH_URLS.items():
        if s_name in site_clean:
            webbrowser.open(url_template.format(q=q_clean))
            return f"Searching for '{query}' on {s_name.title()}."
    webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote_plus(site + ' ' + query)}")
    return f"Searching for '{query}' on {site}."

def play_on_youtube(query: str) -> str:
    """Searches and directly plays a video/song on YouTube in real-time."""
    query_clean = query.strip()
    if not query_clean or query_clean in ["koi song", "song", "gana", "koi", "music", "koi gana", "koi bhi", "video", "koi video"]:
        query_clean = "top trending songs"

    encoded = urllib.parse.quote_plus(query_clean)
    search_url = f"https://www.youtube.com/results?search_query={encoded}"

    # Try to extract first video ID for direct watch page + autoplay
    video_id = None
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        res = requests.get(search_url, headers=headers, timeout=2.5)
        if res.status_code == 200:
            import re
            matches = re.findall(r'/watch\?v=([a-zA-Z0-9_-]{11})', res.text)
            if not matches:
                matches = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', res.text)
            if matches:
                video_id = matches[0]
    except Exception:
        pass

    if video_id:
        watch_url = f"https://www.youtube.com/watch?v={video_id}&autoplay=1"
        try:
            webbrowser.open(watch_url)
        except Exception:
            pass
        return f"Playing {query_clean} directly on YouTube."
    else:
        # Fallback: Open search page and auto-trigger play
        try:
            webbrowser.open(search_url)
        except Exception:
            pass

        def _auto_play():
            try:
                import time
                time.sleep(2.8)
                pyautogui.press('enter')
                time.sleep(0.4)
                pyautogui.press('k')
            except Exception:
                pass

        import threading
        threading.Thread(target=_auto_play, daemon=True).start()
        return f"Playing {query_clean} on YouTube."

def search_google(query: str) -> str:
    """Performs a Google search."""
    encoded = urllib.parse.quote_plus(query.strip())
    url = f"https://www.google.com/search?q={encoded}"
    webbrowser.open(url)
    return f"Searching Google for {query}."

def video_play_pause() -> str:
    """Toggles play/pause for active video or browser media."""
    pyautogui.press('k')
    return "Toggled play and pause."

def video_fullscreen() -> str:
    """Toggles fullscreen mode."""
    pyautogui.press('f')
    return "Toggled fullscreen."

def video_next() -> str:
    """Skips to the next video."""
    pyautogui.hotkey('shift', 'n')
    return "Skipped to next video."

def video_prev() -> str:
    """Returns to the previous video."""
    pyautogui.hotkey('shift', 'p')
    return "Returning to previous video."

def video_forward() -> str:
    """Fast-forwards 10 seconds."""
    pyautogui.press('l')
    return "Skipped forward 10 seconds."

def video_rewind() -> str:
    """Rewinds 10 seconds."""
    pyautogui.press('j')
    return "Rewound 10 seconds."

def video_mute() -> str:
    """Toggles mute on video."""
    pyautogui.press('m')
    return "Toggled video mute."

def scroll_page(direction: str = "down") -> str:
    """Scrolls active page down or up."""
    amount = -750 if direction == "down" else 750
    pyautogui.scroll(amount)
    return f"Scrolled page {direction}."

def browser_nav(action: str) -> str:
    """Performs browser navigation (refresh, back, forward, new tab, close tab)."""
    act = action.lower()
    if "refresh" in act or "reload" in act:
        pyautogui.hotkey('ctrl', 'r')
        return "Refreshed the page."
    elif "back" in act or "peeche" in act:
        pyautogui.hotkey('alt', 'left')
        return "Navigated back."
    elif "forward" in act or "aage" in act:
        pyautogui.hotkey('alt', 'right')
        return "Navigated forward."
    elif "new tab" in act or "naya tab" in act:
        pyautogui.hotkey('ctrl', 't')
        return "Opened new browser tab."
    elif "close tab" in act or "tab band" in act:
        pyautogui.hotkey('ctrl', 'w')
        return "Closed browser tab."
    return "Browser action executed."

def press_key(key: str) -> str:
    """Presses a single key (e.g. enter, space, esc)."""
    try:
        pyautogui.press(key.lower().strip())
        return f"Pressed {key}."
    except Exception as e:
        return f"Could not press key: {e}"

def type_and_submit(text: str, submit: bool = False) -> str:
    """Types text at current active cursor and optionally presses Enter."""
    try:
        pyautogui.write(text, interval=0.03)
        if submit:
            import time
            time.sleep(0.2)
            pyautogui.press('enter')
        return f"Typed: '{text}'"
    except Exception as e:
        return f"Could not type text: {e}"

def get_battery_status() -> str:
    """Checks laptop battery percentage and charging state."""
    battery = psutil.sensors_battery()
    if not battery:
        return "Battery information is not available on this system."
    percent = battery.percent
    plugged = battery.power_plugged
    state = "charging and plugged in" if plugged else "running on battery"
    return f"Laptop battery is at {percent} percent, and it is {state}."

def get_system_stats() -> dict:
    """Returns detailed real-time telemetry metrics."""
    cpu = psutil.cpu_percent(interval=0.2)
    mem = psutil.virtual_memory()
    battery = psutil.sensors_battery()
    
    bat_pct = battery.percent if battery else 100
    bat_plugged = battery.power_plugged if battery else True
    
    try:
        b_list = sbc.get_brightness()
        brightness = b_list[0] if isinstance(b_list, list) and b_list else 50
    except Exception:
        brightness = 50

    return {
        "cpu": cpu,
        "ram": mem.percent,
        "ram_used_gb": round(mem.used / (1024**3), 2),
        "ram_total_gb": round(mem.total / (1024**3), 2),
        "battery": bat_pct,
        "battery_plugged": bat_plugged,
        "brightness": brightness
    }

def clean_ram() -> str:
    """Flushes working set memory cache for cleaner performance."""
    try:
        handle = ctypes.windll.kernel32.GetCurrentProcess()
        ctypes.windll.psapi.EmptyWorkingSet(handle)
        return "Memory cache cleared. Working memory optimized."
    except Exception as e:
        return f"Could not optimize RAM: {e}"

def set_brightness(level: int) -> str:
    """Sets screen brightness (0 to 100)."""
    if not sbc:
        return "Brightness control is not accessible on this system."
    try:
        level = max(0, min(100, int(level)))
        sbc.set_brightness(level)
        return f"Screen brightness set to {level} percent."
    except Exception as e:
        return f"Could not adjust brightness: {e}"

def change_brightness_relative(delta: int) -> str:
    """Increases or decreases brightness by delta."""
    if not sbc:
        return "Brightness control is not accessible on this system."
    try:
        current = sbc.get_brightness()
        cur_val = current[0] if isinstance(current, list) and current else 50
        target = max(0, min(100, cur_val + delta))
        sbc.set_brightness(target)
        direction = "Increased" if delta > 0 else "Decreased"
        return f"{direction} brightness to {target} percent."
    except Exception as e:
        return f"Failed to adjust brightness: {e}"

def get_weather(city: str = "Delhi") -> str:
    """Fetches real-time weather using Open-Meteo API."""
    try:
        city_clean = city.strip() or "Delhi"
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={urllib.parse.quote(city_clean)}&count=1"
        res = requests.get(geo_url, verify=False, timeout=5).json()
        if not res.get("results"):
            return f"Could not locate weather data for {city_clean}."
        
        loc = res["results"][0]
        name = loc.get("name", city_clean)
        lat, lon = loc["latitude"], loc["longitude"]

        w_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        w_res = requests.get(w_url, verify=False, timeout=5).json()
        current = w_res.get("current_weather", {})
        temp = current.get("temperature", "unknown")
        wind = current.get("windspeed", "unknown")
        return f"Current temperature in {name} is {temp} degrees Celsius with wind speed around {wind} kilometers per hour."
    except Exception:
        return "Weather service is temporarily unavailable."

def get_crypto_price(coin: str = "bitcoin") -> str:
    """Fetches live cryptocurrency price in INR and USD."""
    try:
        c = "bitcoin"
        if "eth" in coin.lower() or "ethereum" in coin.lower():
            c = "ethereum"
        elif "sol" in coin.lower() or "solana" in coin.lower():
            c = "solana"

        url = f"https://api.coingecko.com/api/v3/simple/price?ids={c}&vs_currencies=usd,inr"
        res = requests.get(url, verify=False, timeout=5).json()
        if c in res:
            usd = res[c].get("usd", "unknown")
            inr = res[c].get("inr", "unknown")
            return f"The live price of {c.title()} is {usd:,} US Dollars, which is approximately {inr:,} Indian Rupees."
        return "Could not retrieve cryptocurrency price right now."
    except Exception:
        return "Financial data service is temporarily offline."

def get_latest_news() -> str:
    """Fetches top 2 news headlines."""
    try:
        feed = feedparser.parse("https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-IN&gl=IN&ceid=IN:en")
        if feed.entries and len(feed.entries) >= 2:
            h1 = feed.entries[0].title.split(" - ")[0]
            h2 = feed.entries[1].title.split(" - ")[0]
            return f"Top headlines: First, {h1}. Second, {h2}."
        return "Could not retrieve news headlines at the moment."
    except Exception:
        return "News feed is currently unreachable."

def read_clipboard() -> str:
    """Reads whatever text is currently in Windows clipboard."""
    try:
        content = pyperclip.paste().strip()
        if not content:
            return "Your clipboard is currently empty."
        if len(content) > 200:
            return f"Your clipboard contains {len(content)} characters. Here is the beginning: {content[:150]}"
        return f"Your clipboard contains: {content}"
    except Exception as e:
        return f"Could not read clipboard: {e}"

def execute_hotkey(action: str) -> str:
    """Executes computer hotkeys."""
    act = action.lower()
    if "desktop" in act or "minimize" in act:
        pyautogui.hotkey("win", "d")
        return "Minimized all windows and showing desktop."
    elif "switch" in act:
        pyautogui.hotkey("alt", "tab")
        return "Switched window."
    elif "close tab" in act:
        pyautogui.hotkey("ctrl", "w")
        return "Closed current tab."
    elif "new tab" in act:
        pyautogui.hotkey("ctrl", "t")
        return "Opened new browser tab."
    elif "explorer" in act:
        pyautogui.hotkey("win", "e")
        return "Opened File Explorer."
    return "Hotkey executed."

def type_text(text: str) -> str:
    """Types text at current active cursor."""
    try:
        pyautogui.write(text, interval=0.03)
        return "Typed the requested text."
    except Exception as e:
        return f"Failed to type text: {e}"

def get_network_info() -> str:
    """Checks local IP and internet connection."""
    hostname = socket.gethostname()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return f"Host is {hostname}, local IP is {ip}, and internet connection is active."
    except Exception:
        return f"Host is {hostname}, offline or not connected to active internet."

def get_time_date() -> str:
    """Returns formatted current time and date."""
    now = datetime.datetime.now()
    time_str = now.strftime("%I:%M %p")
    date_str = now.strftime("%A, %B %d, %Y")
    return f"The current time is {time_str}, today is {date_str}."

def take_screenshot() -> str:
    """Takes a screenshot of the laptop screen and saves it."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filepath = os.path.join(SCREENSHOTS_DIR, f"screenshot_{timestamp}.png")
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)
        return "Screenshot captured and saved to your screenshots folder."
    except Exception as e:
        return f"Failed to take screenshot: {e}"

def change_volume(action: str) -> str:
    """Adjusts laptop volume."""
    action = action.lower()
    if "up" in action or "increase" in action or "badhao" in action:
        for _ in range(5):
            pyautogui.press("volumeup")
        return "Increased volume."
    elif "down" in action or "decrease" in action or "kam" in action:
        for _ in range(5):
            pyautogui.press("volumedown")
        return "Decreased volume."
    elif "mute" in action or "unmute" in action:
        pyautogui.press("volumemute")
        return "Toggled volume mute."
    return "Volume command not recognized."

def lock_pc() -> str:
    """Locks the Windows workstation."""
    ctypes.windll.user32.LockWorkStation()
    return "Locking your laptop screen now."
