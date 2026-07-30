import datetime
import sys
from modules.voice import speak
import keyboard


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


def pause_media():

    keyboard.send("play/pause media")


def next_track():

    keyboard.send("next track")


def previous_track():

    keyboard.send("previous track")