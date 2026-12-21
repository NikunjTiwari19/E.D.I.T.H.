import sounddevice as sd
import numpy as np
import time
from voice.speech_recognition import speech_rec

def listen(threshold=0.010, silence_duration=1.0, timeout=15):
    frequency = 16000
    FRAME = 512
    chunks = []
    speaking = False
    silence_start = None
    start_time = time.time()

    print("Listening...")
    with sd.InputStream(samplerate=frequency, channels=1, dtype="float32", blocksize=FRAME) as mic:
        while time.time() - start_time < timeout:
            block, _ = mic.read(FRAME)
            chunk = block[:, 0].copy()

            # Calculate volume (RMS energy) of the current frame
            rms = np.sqrt(np.mean(chunk ** 2))

            if rms > threshold:
                if not speaking:
                    speaking = True
                    print("Speech started...")
                silence_start = None
                chunks.append(chunk)
            elif speaking:
                chunks.append(chunk)
                if silence_start is None:
                    silence_start = time.time()
                elif time.time() - silence_start >= silence_duration:
                    print("Speech ended.")
                    break
    audio = np.concatenate(chunks) if chunks else np.array([], dtype=np.float32)
    return speech_rec(audio,frequency)

