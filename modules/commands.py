import sys
import os
import subprocess
import datetime
from modules.voice import speak


def process_command(command):

    command = command.lower()

    if "calculator" in command:
        speak("Opening Calculator")
        os.system("start calc")

    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("start notepad")

    elif "chrome" in command:
        speak("Opening Google Chrome")
        os.system("start chrome")

    elif "visual studio code" in command or "vs code" in command:
        speak("Opening Visual Studio Code")
        os.system("code")

    elif "file explorer" in command or "explorer" in command:
        speak("Opening File Explorer")
        os.system("explorer")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")
        print(current_time)
    elif "exit" in command or "goodbye" in command:

        speak("Goodbye, Zaynn.")

        print("Shutting down...")

        sys.exit()

    else:
        speak("Sorry, I don't know that command yet.")