import pyttsx3
import sounddevice as sd
import numpy as np
import threading
import time


def speak(text):

    if not text:
        return

    print(f"🔊 JARVIS: {text}")

    engine = pyttsx3.init()

    engine.setProperty("rate", 175)
    engine.setProperty("volume", 1.0)

    interrupted = threading.Event()

    def monitor_microphone():

        sample_rate = 16000
        block_size = 1024

        # Start fairly high to avoid background noise triggering it
        VOICE_THRESHOLD = 900

        try:
            with sd.InputStream(
                samplerate=sample_rate,
                channels=1,
                dtype="int16",
                blocksize=block_size,
            ) as stream:

                while not interrupted.is_set():

                    data, overflow = stream.read(block_size)

                    volume = np.mean(np.abs(data))

                    if volume > VOICE_THRESHOLD:

                        print("🛑 Voice detected — interrupting JARVIS!")

                        interrupted.set()

                        # Stop JARVIS immediately
                        engine.stop()

                        break

        except Exception as e:
            print(f"🎤 Interrupt monitor error: {e}")

    # Start microphone monitor
    monitor = threading.Thread(
        target=monitor_microphone,
        daemon=True
    )

    monitor.start()

    try:

        engine.say(text)

        # IMPORTANT:
        # Keep runAndWait() — this is what makes your TTS work.
        engine.runAndWait()

    except Exception as e:

        print(f"TTS error: {e}")

    finally:

        interrupted.set()

        try:
            engine.stop()
        except:
            pass

        monitor.join(timeout=0.5)

        print("✅ Speech finished.")



