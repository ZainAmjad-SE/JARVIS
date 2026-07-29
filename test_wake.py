import time
import queue
import numpy as np
import sounddevice as sd
from openwakeword.model import Model


SAMPLE_RATE = 16000
FRAME_SIZE = 1280

# Start here.
THRESHOLD = 0.35

# After detecting, don't allow the same phrase to trigger repeatedly.
COOLDOWN_SECONDS = 2.0


def create_detector():
    print("🔄 Loading fresh wake detector...")

    model = Model(
        wakeword_models=["hey_jarvis"]
    )

    print("✅ Detector ready.")

    return model


def create_audio_queue():
    return queue.Queue(maxsize=20)


def create_stream(audio_queue):

    def callback(indata, frames, time_info, status):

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

    return sd.InputStream(
        samplerate=SAMPLE_RATE,
        blocksize=FRAME_SIZE,
        channels=1,
        dtype="int16",
        callback=callback,
    )


def wait_for_wake():

    model = create_detector()
    audio_queue = create_audio_queue()

    stream = create_stream(audio_queue)
    stream.start()

    print("🎤 Listening for: HEY JARVIS")

    try:

        while True:

            try:
                audio = audio_queue.get(timeout=2)

            except queue.Empty:
                print("\n⚠️ No audio received.")
                continue

            audio = audio.flatten()

            prediction = model.predict(audio)

            score = prediction["hey_jarvis"]

            print(
                f"\rWake score: {score:.3f}   ",
                end="",
                flush=True
            )

            if score >= THRESHOLD:

                print("\n🟢 HEY JARVIS DETECTED!")

                return True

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

        # Give PortAudio a moment to release the microphone.
        time.sleep(0.5)


print("=" * 45)
print("       JARVIS WAKE DETECTOR TEST")
print("=" * 45)

try:

    cycle = 1

    while True:

        print(f"\n\n========== CYCLE {cycle} ==========")

        wait_for_wake()

        print("🟢 JARVIS WOULD WAKE NOW")
        print("⏳ Simulating JARVIS being awake for 3 seconds...")

        time.sleep(3)

        print("🌙 JARVIS WOULD GO TO SLEEP")

        print(f"⏳ Waiting {COOLDOWN_SECONDS} seconds...")

        time.sleep(COOLDOWN_SECONDS)

        cycle += 1


except KeyboardInterrupt:

    print("\n\n🛑 Test stopped by user.")