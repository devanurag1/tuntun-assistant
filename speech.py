import sys
import pyaudiowpatch
sys.modules['pyaudio'] = pyaudiowpatch

import speech_recognition as sr
from speak import speak

def take_command(prompt=False) -> str:
    """
    Listens to the microphone and returns the recognized text.
    If prompt is True, Tuntun can optionally acknowledge the listening state.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        # Pause before processing to accommodate for background noise
        r.pause_threshold = 1.0 
        r.adjust_for_ambient_noise(source, duration=0.5)
        
        print("Listening...")
        
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
        except sr.WaitTimeoutError:
            return "none"
        except sr.UnknownValueError:
            return "none"
        except sr.RequestError as e:
            print(f"STT Error: {e}")
            speak("I am having trouble connecting to the speech recognition service. Please check your internet connection.")
            return "none"
        except Exception as e:
            print(f"Error: {e}")
            return "none"
