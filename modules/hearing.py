import os
import time
import queue

import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from dotenv import load_dotenv
from groq import Groq


# =========================================================
# CONFIGURATION
# =========================================================

THRESHOLD = 400
SILENCE_LIMIT = 10
MAX_WAIT = 10

SAMPLE_RATE = 16000
BLOCK_SIZE = 1024


# =========================================================
# GROQ
# =========================================================

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY_1")
)


# =========================================================
# LISTEN
# =========================================================

def listen():

    print("🎤 Listening... Speak now!")

    audio_queue = queue.Queue()
    recorded_audio = []

    silence_count = 0
    started = False

    def callback(indata, frames, time_info, status):

        if status:
            print(status)

        audio_queue.put(indata.copy())

    start_record = time.time()

    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16",
        callback=callback,
        blocksize=BLOCK_SIZE,
    ):

        while True:

            try:
                data = audio_queue.get()

            except queue.Empty:

                print("⚠️ No microphone data received.")
                return ""

            volume = np.mean(np.abs(data))


            # ---------------------------------------------
            # WAITING FOR SPEECH
            # ---------------------------------------------

            if not started:

                if volume > THRESHOLD:

                    started = True
                    recorded_audio.append(data)

                # Don't wait forever if nothing is said
                if time.time() - start_record > MAX_WAIT:

                    print("⏱️ No speech detected.")
                    return ""


            # ---------------------------------------------
            # RECORDING SPEECH
            # ---------------------------------------------

            else:

                recorded_audio.append(data)

                if volume < THRESHOLD:

                    silence_count += 1

                else:

                    silence_count = 0


                # Stop after enough silence
                if silence_count > SILENCE_LIMIT:

                    break


    recording_time = time.time() - start_record

    print(f"Recording took: {recording_time:.2f} seconds")


    # =====================================================
    # COMBINE AUDIO
    # =====================================================

    if not recorded_audio:

        return ""

    recording = np.concatenate(
        recorded_audio,
        axis=0
    )


    # =====================================================
    # SAVE AUDIO
    # =====================================================

    write(
        "recording.wav",
        SAMPLE_RATE,
        recording
    )


    # =====================================================
    # GROQ TRANSCRIPTION
    # =====================================================

    print("🧠 Processing via Groq...")

    start_transcribe = time.time()

    try:

        with open("recording.wav", "rb") as audio_file:

            transcription = client.audio.transcriptions.create(

                file=(
                    "recording.wav",
                    audio_file.read()
                ),

                model="whisper-large-v3-turbo",

                language="en",

                response_format="text",

                prompt=(
                    "The speaker is talking to a personal AI assistant "
                    "named JARVIS. Common commands include: "
                    "open calculator, open Chrome, open Notepad, "
                    "open Visual Studio Code, open File Explorer, "
                    "tell me the time, shut down, go to sleep, "
                    "goodbye, and wake up Jarvis."
                )
            )


        # Groq can return plain text with response_format="text"
        text = transcription.strip()

        transcription_time = time.time() - start_transcribe

        print(
            f"Transcription took: "
            f"{transcription_time:.2f} seconds"
        )

        print(f"You said: {text}")


        if not text:

            return ""


        return text


    except Exception as e:

        print(f"❌ Groq transcription error: {e}")

        return ""

