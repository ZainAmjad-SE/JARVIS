from modules.audio import detect_wake_word
from modules.hearing import listen
from modules.commands import process_command

print("=" * 40)
print("        JARVIS ONLINE")
print("=" * 40)

while True:

    detect_wake_word()

    print("🎙 Listening for commands...")

    while True:

        command = listen()

        if not command:
            continue

        command = command.lower().replace("-", " ")

        if any(word in command for word in [
          "goodbye",
          "good bye",
          "bye",
          "go to sleep",
          "sleep", 
          "close yourself" ,
          "close" ,
          "ok bye" ,
        ]):
         print("🌙 Going to sleep...")
         break

        result = process_command(command)

        if result == "off":
         break