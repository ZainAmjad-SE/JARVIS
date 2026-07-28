THRESHOLD = 400
SILENCE_LIMIT = 10
MAX_WAIT = 10

import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import time
import queue

# Load the Whisper model only once
model = whisper.load_model("tiny")


def listen():
    sample_rate = 16000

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
        samplerate=sample_rate,
        channels=1,
        dtype="int16",
        callback=callback,
        blocksize=1024,
    ):

        while True:

            try:
                data = audio_queue.get()
            except queue.Empty:
                print("⚠️ No microphone data received.")
                return ""

            volume = np.mean(np.abs(data))

            if not started:

                if volume > THRESHOLD:
                    started = True
                    recorded_audio.append(data)

            else:

                recorded_audio.append(data)

                if volume < THRESHOLD:
                    silence_count += 1
                else:
                    silence_count = 0

                if silence_count > SILENCE_LIMIT:
                    break

    print(f"Recording took: {time.time() - start_record:.2f} seconds")

    recording = np.concatenate(recorded_audio, axis=0)

    if np.mean(np.abs(recording)) < THRESHOLD:
        return ""

    write("recording.wav", sample_rate, recording)

    print("🧠 Processing...")

    start_transcribe = time.time()

    result = model.transcribe(
    "recording.wav",
    language="en"
    )

    print(f"Transcription took: {time.time() - start_transcribe:.2f} seconds")

    text = result["text"].strip()

    print(f"You said: {text}")

    print(f"You said: {text}")

    if not text:
     return ""
    
    return text