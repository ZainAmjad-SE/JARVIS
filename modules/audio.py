import whisper
import sounddevice as sd
import numpy as np
wake_model = whisper.load_model("tiny")

WAKE_WORDS = [
    "hey jarvis",
    "wake up jarvis",
    "jarvis",
    "hello jarvis",
    "okay jarvis",
    "ok jarvis",
    "yo jarvis",
]


def detect_wake_word():

    print("🌙 Sleeping...")
    print("🎤 Waiting for wake word...")

    sample_rate = 16000

    while True:

        recording = sd.rec(
            int(2 * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype="float32"
        )

        sd.wait()

        audio = recording.flatten()

        result = wake_model.transcribe(
            audio,
            language="en"
        )

        text = result["text"].lower().strip()

        print("Heard:", text)

        if (
            "jar" in text
            or "jarvis" in text
            or "jarway" in text
            or "jarways" in text
            or "jervis" in text
        ):
            print("🟢 Wake detected!")
            return
        