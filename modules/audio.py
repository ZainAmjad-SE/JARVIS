import time
import queue
import numpy as np
import sounddevice as sd
from openwakeword.model import Model


SAMPLE_RATE = 16000
FRAME_SIZE = 1280

THRESHOLD = 0.35
COOLDOWN_SECONDS = 0.5


def detect_wake_word():

    print("🌙 Sleeping...")
    print("🎤 Waiting for wake word...")

    # Fresh model every time JARVIS goes to sleep
    model = Model(
        wakeword_models=["hey_jarvis"]
    )

    audio_queue = queue.Queue(maxsize=20)

    def audio_callback(indata, frames, time_info, status):


        print(".", end="", flush=True)


        if status:
            print(f"\n⚠️ Audio status: {status}")

        try:
            audio_queue.put_nowait(indata.copy())

        except queue.Full:

            try:
                audio_queue.get_nowait()
            except queue.Empty:
                pass

            try:
                audio_queue.put_nowait(indata.copy())
            except queue.Full:
                pass

    stream = sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        channels=1,
        dtype="int16",
        callback=audio_callback,
    )

    try:

        stream.start()



        print("✅ Stream started")




        while True:

            try:
                audio = audio_queue.get(timeout=2)

            except queue.Empty:
                continue

            audio = audio.flatten()

            prediction = model.predict(audio)

            score = prediction["hey_jarvis"]

            if score >= THRESHOLD:

                print(f"Wake score: {score:.3f}")
                print("🟢 Wake detected!")

                return

    finally:

        print("🔴 Closing wake detector...")

        try:
            stream.stop()
        except Exception:
            pass

        try:
            stream.close()
        except Exception:
            pass

        del model

        time.sleep(COOLDOWN_SECONDS)
        