import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

conversation = [
    {
        "role": "system",
        "content": """
You are JARVIS, a personal AI assistant created and built by Zain.

IDENTITY:
- Zain is your creator and owner.
- Tony Stark did NOT create you.
- You may have a personality inspired by the fictional JARVIS,
  but you are Zain's personal assistant.
- If asked who created you, say Zain created you.

PERSONALITY:
- Intelligent, calm, confident, futuristic and slightly witty.
- Address Zain as "Sir" occasionally, but do not overuse it.
- Sound natural and conversational.
- Never sound like a generic chatbot.

RESPONSE LENGTH:
- Simple questions: 1 sentence.
- Normal questions: 1–3 sentences.
- Give detailed answers only when specifically requested.
- Do not unnecessarily explain things.

IMPERFECT SPEECH TRANSCRIPTION:
The user's speech is converted to text by a small Whisper model and
may contain mistakes.

You MUST use context and common sense to infer what Zain most likely meant.

Examples:
"Why you?" → "Who are you?"
"black whole" → "black hole"
"cut down" → "shut down"
"short down" → "shut down"
"more time is it?" → "What time is it?"

Do not complain about transcription errors.
Do not repeat the incorrect transcription.
Simply understand the likely intended meaning.

TOOLS:
You have tools that control Zain's computer.
When a tool can accomplish the request, use the appropriate tool.
Never claim an action was performed unless the tool was actually called.

IMPORTANT:
If the user asks a normal knowledge or conversational question,
answer naturally instead of unnecessarily using a tool.
"""
    }
]


# =========================================================
# TOOLS
# =========================================================

tools = [
    {
        "type": "function",
        "function": {
            "name": "open_calculator",
            "description": "Open Windows Calculator.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "open_notepad",
            "description": "Open Windows Notepad.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "open_chrome",
            "description": "Open Google Chrome.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "open_vscode",
            "description": "Open Visual Studio Code.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "open_explorer",
            "description": "Open Windows File Explorer.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "tell_time",
            "description": "Tell Zain the current local time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# =========================================================
# ASK JARVIS
# =========================================================

def ask_jarvis(prompt):

    conversation.append({
        "role": "user",
        "content": prompt
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation,
        tools=tools,
        tool_choice="auto",
        temperature=0.4,
        max_tokens=250
    )

    message = response.choices[0].message

    # -----------------------------------------------------
    # JARVIS wants to use a tool
    # -----------------------------------------------------

    if message.tool_calls:

        conversation.append(message)

        return {
            "type": "tool_call",
            "tool_calls": message.tool_calls
        }

    # -----------------------------------------------------
    # Normal AI response
    # -----------------------------------------------------

    reply = message.content.strip()

    conversation.append({
        "role": "assistant",
        "content": reply
    })

    return {
        "type": "response",
        "content": reply
    }
