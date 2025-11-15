# Realtime Vosk transcription + WebRTC VAD endpointing

import os
import time
import wave
import tempfile
import collections
from collections.abc import Iterable
import pyaudio
import webrtcvad
import json
from vosk import Model, KaldiRecognizer

# -----------------------------
# Configuration
# -----------------------------

aggressive = 2              # VAD aggressiveness (0–3)
chunk_duration_ms = 30      # VAD chunk size
preroll_ms = 300            # audio to keep before speech starts
tail_silence_ms = 600       # silence required to end recording
min_record_ms = 400         # minimum speech length

rate = 16000                # sample rate (Hz)
channels = 1
format = pyaudio.paInt16

chunk_ms = chunk_duration_ms
chunk = int(rate * chunk_ms / 1000)

preroll_chunks = max(1, int(preroll_ms / chunk_ms))
tail_silence_chunks = max(1, int(tail_silence_ms / chunk_ms))
min_record_chunks = max(1, int(min_record_ms / chunk_ms))

# -----------------------------
# Setup Microphone / PyAudio
# -----------------------------

p = pyaudio.PyAudio()
stream = p.open(
    format=format,
    channels=channels,
    rate=rate,
    input=True,
    frames_per_buffer=chunk,
)

# -----------------------------
# Setup VAD + Vosk
# -----------------------------

vad = webrtcvad.Vad(aggressive)

model = Model("/home/sam/vosk-model")
recognizer = KaldiRecognizer(model, rate)

# -----------------------------
# Helper Functions
# -----------------------------

def read_chunk():
    """Reads a single audio chunk from the microphone."""
    return stream.read(chunk, exception_on_overflow=False)

def is_speech(data):
    """Returns True if the chunk contains speech."""
    return vad.is_speech(data, rate)

# -----------------------------
# Main Loop
# -----------------------------

print("Listening...")

ring_buffer = collections.deque(maxlen=preroll_chunks)

try:
    while True:

        # Wait for speech start
        ring_buffer.clear()
        while True:
            data = read_chunk()
            ring_buffer.append(data)

            if is_speech(data):
                break

        # ---- Speech started ----
        voiced_chunks = list(ring_buffer)
        silence_count = 0
        total_chunks = 0

        while True:
            data = read_chunk()
            voiced_chunks.append(data)
            total_chunks += 1

            if is_speech(data):
                silence_count = 0
            else:
                silence_count += 1

            if silence_count > tail_silence_chunks:
                break

        # Enforce minimum record duration
        if total_chunks < min_record_chunks:
            continue

        # --------------------------------------------
        # Process the audio chunk with Vosk
        # --------------------------------------------
        full_audio = b"".join(voiced_chunks)

        if recognizer.AcceptWaveform(full_audio):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")
        else:
            # fallback partial result
            part = json.loads(recognizer.FinalResult())
            text = part.get("text", "")

        if text.strip():
            print("You:", text)

except KeyboardInterrupt:
    print("\nStopping…")

finally:
    stream.stop_stream()
    stream.close()
    p.terminate()
    print("Done.")
