from modules.audio import detect_wake_word
from modules.hearing import listen
from modules.voice import speak
from modules.commands import process_command


print("=" * 40)
print("        JARVIS ONLINE")
print("=" * 40)


while True:

    # ==========================================
    # SLEEPING / WAKE WORD
    # ==========================================

    detect_wake_word()

    print("🎙 Listening for commands...")


    # ==========================================
    # ACTIVE CONVERSATION
    # ==========================================

    while True:

        command = listen()

        if not command:
            continue


        import re

        command = command.lower().replace("-", " ")
        command = re.sub(r"[^\w\s]", "", command)


        # ==========================================
        # GO TO SLEEP
        # ==========================================

        if any(word in command for word in [
            "goodbye",
            "good bye",
            "bye",
            "go to sleep",
            "sleep",
            "close yourself",
            "ok bye",
            "goodnight" ,
            "good night" ,
        ]):

            print("🌙 Going to sleep...")
            break


        # ==========================================
        # SHUTDOWN
        # ==========================================

        if any(word in command for word in [
            "shutdown",
            "shut down",
            "shut it down",
            "power off",
            "turn yourself off",
            "cut down",
            "turn it off",
            "exit Jarvis" ,
            "quit Jarvis" ,
        ]):

            print("🔴 JARVIS OFF")
            speak("Shutting down.")

            raise SystemExit

        process_command(command)