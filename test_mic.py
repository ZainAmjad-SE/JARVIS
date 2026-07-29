import sounddevice as sd
import numpy as np
import time

SAMPLE_RATE = 16000
FRAME_SIZE = 1280

frame_count = 0

print("🎤 Microphone test starting...")
print("Speak normally for 60 seconds.")
print("Press Ctrl+C to stop.\n")


def callback(indata, frames, time_info, status):
    global frame_count

    frame_count += 1

    volume = np.mean(np.abs(indata))

    if frame_count % 10 == 0:
        print(
            f"\rFrames: {frame_count:,} | Mic level: {volume:.1f}     ",
            end="",
            flush=True
        )

    if status:
        print(f"\n⚠️ Audio status: {status}")


with sd.InputStream(
    samplerate=SAMPLE_RATE,
    blocksize=FRAME_SIZE,
    channels=1,
    dtype="int16",
    callback=callback,
):
    print("✅ Microphone active.\n")

    try:
        while True:
            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\n\n🛑 Test stopped.")