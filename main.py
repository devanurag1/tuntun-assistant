import time
from speak import speak
from speech import take_command
from commands import parse_and_execute

WAKE_WORDS = ["hey tuntun", "hey tun tun", "hey tune tune", "hey tin tin", "hey ton ton", "tuntun", "tun tun"]

def listen_for_wake_word():
    """
    Continuous listening loop with low CPU usage for the wake word.
    """
    speak("Tuntun is now online and listening.")
    while True:
        try:
            # Listen for the wake word without constantly prompting
            query = take_command(prompt=False)
            
            if query == "none":
                time.sleep(0.1)
                continue
                
            if any(word in query for word in WAKE_WORDS):
                speak("Yes sir? I am active. What can I do for you?")
                
                silence_count = 0
                while True:
                    # Now listen for the actual commands without needing the wake word
                    command = take_command(prompt=True)
                    
                    if command != "none":
                        silence_count = 0 # Reset silence counter when command is spoken
                        
                        if "go to sleep" in command or "rest" in command:
                            speak("Going back to standby mode. Just call my name when you need me.")
                            break
                        elif "goodbye tuntun" in command or "stop listening" in command or "exit" in command:
                            speak("Goodbye. System shutting down.")
                            return # Exits the main loop completely
                        else:
                            parse_and_execute(command)
                    else:
                        silence_count += 1
                        if silence_count >= 4:
                            speak("Nothing heard for a while. Going back to standby.")
                            break
                            
            elif "goodbye tuntun" in query or "stop listening" in query or "exit" in query:
                speak("Goodbye. System shutting down.")
                break
            else:
                # Let the user know they need to say the wake word first
                print(f"Wake word not detected. You said '{query}'. Try saying 'Hey Tuntun' first.")
                
            # Sleep slightly to ensure low CPU utilization in the loop
            time.sleep(0.1)
        except KeyboardInterrupt:
            speak("Force quitting. Goodbye!")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(1)

if __name__ == "__main__":
    listen_for_wake_word()
