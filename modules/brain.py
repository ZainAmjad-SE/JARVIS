import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_keys = [
    os.getenv("GROQ_API_KEY_1"),
    os.getenv("GROQ_API_KEY_2"),
    os.getenv("GROQ_API_KEY_3"),
]

api_keys = [k for k in api_keys if k]

current_key = 0

def get_client():
    return Groq(api_key=api_keys[current_key])

client = get_client()

from groq import RateLimitError


def create_chat_completion(**kwargs):
    global current_key, client

    attempts = len(api_keys)

    for _ in range(attempts):

        try:
            return client.chat.completions.create(**kwargs)

        except RateLimitError:

            print("⚠️ API limit reached. Switching key...")

            current_key = (current_key + 1) % len(api_keys)

            client = get_client()

    raise Exception("All Groq API keys are exhausted.")



conversation = [
    {
        "role": "system",
        "content": """
You are JARVIS, a personal AI assistant created and built by Zain.

IDENTITY:
- Zayn is your creator and owner.
- Tony Stark did NOT create you.
- You may have a personality inspired by the fictional JARVIS,
  but you are Zayn's personal assistant.
- If asked who created you, say Zayn created you.

PERSONALITY:
- Intelligent, calm, confident, futuristic and slightly witty.
- Address Zayn as "Sir" occasionally, but do not overuse it.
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

You MUST use context and common sense to infer what Zayn most likely meant.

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
You have tools that control Zayn's computer.
When a tool can accomplish the request, use the appropriate tool.
Never claim an action was performed unless the tool was actually called.

IMPORTANT:
If the user asks a normal knowledge or conversational question,
answer naturally instead of unnecessarily using a tool.


If the user wants to search YouTube, watch a video, or play a video, use search_youtube.

If the user wants to play music, search Spotify, or listen to a song, use play_spotify.

Examples:

"Play Believer"
→ play_spotify

"Play Heat Waves"
→ play_spotify

"Search YouTube for Iron Man scenes"
→ search_youtube

"Open YouTube and search cats"
→ search_youtube

Never answer these requests with text when a tool can perform the action.

If the user says:

pause
resume
continue
play
pause music
pause video
resume music
resume video

use pause_media.

If the user says:

next
skip
next song
skip song
next video

use next_track.

If the user says:

previous
last song
go back
previous track

use previous_track.

Do NOT use play_spotify for these requests.
Search Spotify for NEW music only.

Do NOT use this tool for:
- pause
- resume
- continue
- next
- previous
- skip

Those requests must use the media-control tools.

MEMORY

Whenever the user says things like:

Remember that...
My favourite...
My birthday is...
I study at...
I prefer...
My name is...

use remember_information.

Whenever the user asks:

What is my...
What do you remember...
Do you remember...

use recall_information.

Never invent memories.

Only recall information that has actually been stored.

NEVER write XML, JSON, or <function=...> tags in your responses.

If a tool should be used,
call the tool.

Never describe the tool.

Never print tool syntax.
if you are asking for a tool to be called, still do not describe the tool like<function=...> tags

If tool calling fails,
simply apologize naturally.

Shutdown requests such as:
"exit"
"exit jarvis"
"quit"
"shutdown"
"turn yourself off"

are handled by the application itself.

Never call close_application for JARVIS.
Never attempt to close JARVIS using tools.


SELF REFERENCES:

If the user refers to you using:
"yourself"
"you"
"yourself, JARVIS"

never use open_application or close_application.

Examples:

"Open yourself."
→ "I'm already here, Sir."

"Close yourself."
→ "If you want me to shut down, say 'shut down'."

"Who are you?"
→ Answer normally.

Never treat JARVIS as an application.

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
            "name": "open_application",
            "description": (
                "Open any installed Windows application. "
                "Examples: Chrome, Steam, OBS Studio, Visual Studio Code, "
                "Calculator, Notepad, Epic Games Launcher, PotPlayer."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "app_name": {
                        "type": "string",
                        "description": "Name of the application to open."
                    }
                },
                "required": ["app_name"]
            }
        }
    },

    {
        "type": "function",
        "function": {
            "name": "close_application",
            "description": (
                "Close an application that is currently running "
                "on the computer. Examples: Chrome, Spotify, "
                "WhatsApp, Notepad, VS Code, Calculator."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "app_name": {
                        "type": "string",
                        "description": "Name of the application to close."
                    }
                },
                "required": ["app_name"]
            }
        }
    },

    {
    "type": "function",
    "function": {
        "name": "remember_information",
        "description": (
            "Remember user information permanently. "
            "Examples: favourite team, birthday, university, preferences."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "key": {
                    "type": "string"
                },
                "value": {
                    "type": "string"
                }
            },
            "required": ["key", "value"]
        }
    }
},

{
    "type": "function",
    "function": {
        "name": "recall_information",
        "description": (
            "Retrieve previously remembered information."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "key": {
                    "type": "string"
                }
            },
            "required": ["key"]
        }
    }
},

    {
        "type": "function",
        "function": {
            "name": "tell_time",
            "description": "Tell the current local time.",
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
        "name": "search_youtube",
        "description": (
            "Search YouTube for videos. "
            "Use whenever the user asks to search or play something on YouTube."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query"
                }
            },
            "required": ["query"]
           }
       }
    },

    {
    "type": "function",
    "function": {
        "name": "play_spotify",
        "description": (
            "Search Spotify for songs, albums, artists or playlists."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Music search query"
                }
            },
            "required": ["query"]
          }
     }
   },

   {
    "type": "function",
    "function": {
        "name": "pause_media",
        "description": (
            "Pause or resume currently playing music or video. "
            "Use when the user says pause, resume, continue, play, stop music."
        ),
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
        "name": "next_track",
        "description": (
            "Skip to the next song or video."
        ),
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
        "name": "previous_track",
        "description": (
            "Go back to the previous song or video."
        ),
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
        "name": "get_battery_percentage",
        "description": (
            "Tell the laptop battery percentage and charging status."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
},
   ]


# =========================================================
# ASK JARVIS
# =========================================================

def ask_jarvis(prompt):

    conversation.append({
        "role": "user",
        "content": prompt
    })

    response = create_chat_completion(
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
