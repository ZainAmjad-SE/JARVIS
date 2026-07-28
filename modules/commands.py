from modules.voice import speak
from modules.apps import (
    open_calculator,
    open_notepad,
    open_chrome,
    open_vscode,
    open_explorer,
)
from modules.system import (
    tell_time,
    sleep_jarvis,
    shutdown_jarvis,
)


def process_command(command):

    command = command.lower()

    if "calculator" in command:
        open_calculator()

    elif "notepad" in command:
        open_notepad()

    elif "chrome" in command:
        open_chrome()

    elif "visual studio code" in command or "vs code" in command:
        open_vscode()

    elif "file explorer" in command or "explorer" in command:
        open_explorer()

    elif "time" in command:
        tell_time()


    elif any(word in command for word in [
    "shutdown",
    "shut down",
    "shut it down",
    "power off",
    "turn yourself off",
    "cut down" ,
    "turn it off" ,
    ]):
      return shutdown_jarvis()

    else:
        speak("Sorry, I don't know that command yet.")
    return None