THRESHOLD = 500
SILENCE_LIMIT = 15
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
    duration = 5

    print("🎤 Listening... Speak now!")


    audio_queue = queue.Queue()
    recorded_audio = []

    threshold = 500
    silence_limit = 15       # about 0.75 sec
    silence_count = 0
    started = False

    def callback(indata, frames, time_info, status):
     audio_queue.put(indata.copy())


    start_record = time.time()

    with sd.InputStream(
        samplerate=sample_rate,
        channels=1,
        dtype="int16",
        callback=callback,
        blocksize=1024):

     while True:

        data = audio_queue.get()

        volume = np.max(np.abs(data))

        if not started:

            if volume > threshold:
                started = True
                recorded_audio.append(data)

        else:

            recorded_audio.append(data)

            if volume < threshold:
                silence_count += 1
            else:
                silence_count = 0

            if silence_count > silence_limit:
                break

    print(f"Recording took: {time.time() - start_record:.2f} seconds")

    recording = np.concatenate(recorded_audio, axis=0)



    if np.max(np.abs(recording)) < 500:
     return ""

    write("recording.wav", sample_rate, recording)

    print("🧠 Processing...")


    start_transcribe = time.time()


    result = model.transcribe("recording.wav")


    print(f"Transcription took: {time.time() - start_transcribe:.2f} seconds")


    return result["text"]