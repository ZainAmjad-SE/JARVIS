import json

from modules.brain import (
    ask_jarvis,
    create_chat_completion,
    conversation,
    tools,
)
from modules.media import (
    search_youtube,
    play_spotify
)
from modules.system import (
    tell_time,
    pause_media,
    next_track,
    previous_track,
)
from modules.battery import get_battery_percentage
from modules.voice import speak
from modules.apps import open_application
from modules.close_apps import close_application
from modules.system import tell_time
from groq import RateLimitError
from modules.memory import remember, recall


# =====================================================
# EXECUTE TOOL
# =====================================================

def execute_tool(tool_name, arguments=None):

    arguments = arguments or {}

    if tool_name == "open_application":

       app_name = arguments.get("app_name", "")

       success = open_application(app_name)

       if success:

         return (
            f"SUCCESS: {app_name} was successfully opened. "
            f"Tell the user it is open."
         )

       return (
        f"FAILURE: {app_name} could not be opened. "
        f"Do NOT claim that it was opened."
       )

    elif tool_name == "close_application":

        app_name = arguments.get("app_name", "")

        success = close_application(app_name)

        if success:

           return (
           f"SUCCESS: {app_name} was successfully closed. "
           f"Tell the user it is closed."
           )

        return (
        f"FAILURE: {app_name} was NOT closed. "
        f"It may not be running or its window could not be closed. "
        f"Do NOT claim that it was closed."
         )

    elif tool_name == "search_youtube":

         query = arguments.get("query", "")

         success = search_youtube(query)

         if success:
           return "YouTube opened."

         return "Failed to open YouTube."

    elif tool_name == "play_spotify":

         query = arguments.get("query", "")

         success = play_spotify(query)

         if success:
            return "Spotify opened."

         return "Failed to open Spotify."

    elif tool_name == "pause_media":

         pause_media()
         return "Media toggled."


    elif tool_name == "next_track":

         next_track()
         return "Skipped."


    elif tool_name == "previous_track":

      previous_track()
      return "Previous track."

    elif tool_name == "tell_time":

        tell_time()
        return "Time provided."
    elif tool_name == "get_battery_percentage":

        return get_battery_percentage()

    elif tool_name == "remember_information":

        remember(
        arguments["key"],
        arguments["value"]
        )

        return "Information remembered."


    elif tool_name == "recall_information":

       value = recall(arguments["key"])

       if value:
          return value

       return "I don't remember that yet."

    else:

        print(f"⚠️ Unknown tool: {tool_name}")
        return "Unknown tool."


# =====================================================
# PROCESS COMMAND
# =====================================================

def process_command(command):

    print("🧠 Thinking...")

    result = ask_jarvis(command)

    # =====================================================
    # NORMAL RESPONSE
    # =====================================================

    if result["type"] == "response":

        reply = result["content"]

        print(f"🤖 {reply}")
        speak(reply)

        return

    # =====================================================
    # TOOL CALL
    # =====================================================

    if result["type"] == "tool_call":

        for tool_call in result["tool_calls"]:

            tool_name = tool_call.function.name

            arguments = json.loads(tool_call.function.arguments)

            print(f"🛠️ Tool selected: {tool_name}")
            print(f"📦 Arguments: {arguments}")

            tool_result = execute_tool(tool_name, arguments)

            tool_message = {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result
            }

            conversation.append(tool_message)

            # Ask Groq for a natural follow-up response
        try:

            response = create_chat_completion(
            model="llama-3.3-70b-versatile",
            messages=conversation,
            tools=tools,
            tool_choice="auto",
            temperature=0.4,
            max_tokens=60
            )

        except Exception as e:

            print(f"⚠️ Groq follow-up error: {e}")

            reply = "The action was completed, Sir."

            print(f"🤖 {reply}")
            speak(reply)

            conversation.append({
                "role": "assistant",
                "content": reply
            })

            return


        # Get Groq's actual response
        message = response.choices[0].message


        # Never allow raw function-call syntax to reach speech
        if message.content:

            reply = message.content.strip()

            if "<function=" in reply or "</function>" in reply:

                reply = "I couldn't complete that action, Sir."


            conversation.append({
                "role": "assistant",
                "content": reply
            })

            print(f"🤖 {reply}")
            speak(reply)

        else:

            reply = "Done, Sir."

            conversation.append({
                "role": "assistant",
                "content": reply
            })

            print(f"🤖 {reply}")
            speak(reply)