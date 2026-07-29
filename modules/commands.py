

import json

from modules.brain import ask_jarvis
from modules.voice import speak

from modules.apps import (
    open_calculator,
    open_notepad,
    open_chrome,
    open_vscode,
    open_explorer,
)

from modules.system import tell_time


def execute_tool(tool_name):

    if tool_name == "open_calculator":
        open_calculator()
        return "Calculator opened."

    elif tool_name == "open_notepad":
        open_notepad()
        return "Notepad opened."

    elif tool_name == "open_chrome":
        open_chrome()
        return "Chrome opened."

    elif tool_name == "open_vscode":
        open_vscode()
        return "Visual Studio Code opened."

    elif tool_name == "open_explorer":
        open_explorer()
        return "File Explorer opened."

    elif tool_name == "tell_time":
        tell_time()
        return "Time provided."

    else:
        print(f"⚠️ Unknown tool: {tool_name}")
        return "Unknown tool."


def process_command(command):

    print(f"🧠 Thinking...")

    result = ask_jarvis(command)

    # =====================================================
    # NORMAL AI RESPONSE
    # =====================================================

    if result["type"] == "response":

        reply = result["content"]

        print(f"🤖 {reply}")
        speak(reply)

        return None

    # =====================================================
    # TOOL CALL
    # =====================================================

    if result["type"] == "tool_call":

        for tool_call in result["tool_calls"]:

            tool_name = tool_call.function.name

            print(f"🛠️ Tool selected: {tool_name}")

            tool_result = execute_tool(tool_name)

            # Tell the AI what happened
            tool_message = {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": tool_result
            }

            from modules.brain import conversation

            conversation.append(tool_message)

        # Ask the AI for a natural response after the action
        from modules.brain import client, conversation, tools

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=conversation,
            tools=tools,
            tool_choice="auto",
            temperature=0.4,
            max_tokens=100
        )

        message = response.choices[0].message

        if message.content:

            reply = message.content.strip()

            conversation.append({
                "role": "assistant",
                "content": reply
            })

            print(f"🤖 {reply}")
            speak(reply)

        return None