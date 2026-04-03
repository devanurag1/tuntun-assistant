import os
import threading
import pyautogui
from speak import speak
from speech import take_command
from apps import open_app

def execute_command(query: str):
    """
    Parses and executes a single command.
    Checks for keywords rather than exact matches.
    """
    if "open" in query or "launch" in query:
        # e.g., "open notepad" -> extract "notepad"
        words = query.split()
        if "open" in words:
            idx = words.index("open")
        elif "launch" in words:
            idx = words.index("launch")
        else:
            return
        
        app_name = " ".join(words[idx+1:])
        if app_name:
            open_app(app_name)
            
    elif "search" in query:
        # e.g., "search Python tutorials"
        query_text = query.replace("search", "").replace("for", "").strip()
        if query_text:
            speak(f"Searching for {query_text}")
            query_encoded = query_text.replace(" ", "+")
            os.system(f"start https://www.google.com/search?q={query_encoded}")
            
    elif "play" in query:
        # e.g., "play Ramayan on YouTube"
        query_text = query.replace("play", "").replace("on youtube", "").strip()
        if query_text:
            speak(f"Playing {query_text} on YouTube")
            query_encoded = query_text.replace(" ", "+")
            os.system(f"start https://www.youtube.com/results?search_query={query_encoded}")
            
    elif "type text" in query:
        speak("What should I type?")
        text = take_command(prompt=True)
        if text != "none":
            pyautogui.write(text, interval=0.05)
            
    elif "press enter" in query:
        pyautogui.press("enter")
        
    elif "shutdown system" in query:
        speak("Are you sure you want to shutdown the system? Say yes or no.")
        ans = take_command(prompt=True)
        if "yes" in ans:
            speak("Shutting down the system. Goodbye!")
            os.system("shutdown /s /t 5")
        else:
            speak("Shutdown cancelled.")
            
    elif "restart system" in query:
        speak("Are you sure you want to restart the system? Say yes or no.")
        ans = take_command(prompt=True)
        if "yes" in ans:
            speak("Restarting the system. I'll be back shortly.")
            os.system("shutdown /r /t 5")
        else:
            speak("Restart cancelled.")
            
    elif "sleep system" in query or "put system to sleep" in query:
        speak("Putting system to sleep.")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
    else:
        speak("I didn't understand the command.")
        print(f"Unknown command: {query}")

def parse_and_execute(query: str):
    """
    Parses a user query. Supports multi-tasking by splitting "and".
    Executes multiple commands concurrently using threading.
    """
    queries = [q.strip() for q in query.split(" and ")]
    threads = []
    
    for q in queries:
        if q:
            # Create a thread for each command to ensure parallel execution
            t = threading.Thread(target=execute_command, args=(q,))
            threads.append(t)
            t.start()
            
    # Wait for all commands to finish processing
    for t in threads:
        t.join()
