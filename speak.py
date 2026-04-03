import pyttsx3

# Initialize the TTS engine globally
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
if voices:
    # Set to first available voice (usually Microsoft David or Zira)
    engine.setProperty('voice', voices[0].id)
    
# Set a natural speaking rate
engine.setProperty('rate', 170)

def speak(text: str):
    """Speaks the given text using offline TTS."""
    print(f"Tuntun: {text}")
    engine.say(text)
    engine.runAndWait()
