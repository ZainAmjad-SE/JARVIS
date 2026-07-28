import os
from modules.voice import speak


def open_calculator():
    speak("Opening Calculator")
    os.system("start calc")


def open_notepad():
    speak("Opening Notepad")
    os.system("start notepad")


def open_chrome():
    speak("Opening Google Chrome")
    os.system("start chrome")


def open_vscode():
    speak("Opening Visual Studio Code")
    os.system("code")


def open_explorer():
    speak("Opening File Explorer")
    os.system("explorer")