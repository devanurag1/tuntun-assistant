import os
import subprocess
from speak import speak

# Define some common applications and their typical commands on Windows
APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "cmd": "cmd.exe",
    "command prompt": "cmd.exe",
    "chrome": "chrome.exe",
    "google chrome": "chrome.exe",
    "edge": "msedge.exe",
    "spotify": "spotify.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "youtube": "start https://www.youtube.com",
    "google": "start https://www.google.com"
}

def open_app(app_name: str):
    """
    Attempts to open a specified application or website.
    """
    app_name = app_name.lower().strip()
    speak(f"Opening {app_name}")
    
    # Check for direct match from the predefined dictionary
    for key, command in APPS.items():
        if key in app_name:
            try:
                # Differentiate between normal exe and URLs
                if command.startswith("start https"):
                    os.system(command)
                else:
                    os.system(f"start {command}")
                return
            except Exception as e:
                print(f"Failed to open {command}: {e}")
                
    # Fallback to Windows search/start if not found
    try:
        subprocess.Popen(f"start {app_name}", shell=True)
    except Exception as e:
        speak(f"Sorry, I could not execute {app_name}")
        print(f"Error opening app {app_name}: {e}")
