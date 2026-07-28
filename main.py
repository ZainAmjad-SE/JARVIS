from modules.hearing import listen
from modules.commands import process_command

print("=" * 40)
print("        JARVIS ONLINE")
print("=" * 40)

while True:


    text = listen()

    if not text:
     continue
    print("You said:", text)

    process_command(text)