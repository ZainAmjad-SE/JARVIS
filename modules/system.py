import datetime
import sys
from modules.voice import speak


def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}")
    print(current_time)


def sleep_jarvis():
    speak("Going back to sleep.")
    print("🌙 Sleeping...")
    return "sleep"


def shutdown_jarvis():
    speak("Shutting down.")
    print("🔴 JARVIS OFF")
    sys.exit()