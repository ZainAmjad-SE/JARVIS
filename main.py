from modules.audio import detect_wake_word
from modules.hearing import listen
from modules.commands import execute_tool
from modules.brain import ask_jarvis
from modules.voice import speak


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


        command = command.lower().replace("-", " ")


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
            "close",
            "ok bye",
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
        ]):

            print("🔴 JARVIS OFF")
            speak("Shutting down.")

            raise SystemExit


        # ==========================================
        # AI BRAIN
        # ==========================================

        print("🧠 Thinking...")

        result = ask_jarvis(command)


        # ==========================================
        # NORMAL AI RESPONSE
        # ==========================================

        if result["type"] == "response":

            reply = result["content"]

            print(f"🤖 {reply}")

            speak(reply)


        # ==========================================
        # AI TOOL CALL
        # ==========================================

        elif result["type"] == "tool_call":

            for tool_call in result["tool_calls"]:

                tool_name = tool_call.function.name

                print(f"🛠️ Tool selected: {tool_name}")

                tool_result = execute_tool(tool_name)

                print(f"✅ {tool_result}")

