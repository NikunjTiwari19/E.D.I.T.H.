import speech_recognition as sr
import sounddevice as sd
import numpy as np
import time

frequency = 16000
FRAME = 512

def listen(threshold=0.010, silence_duration=1.0, timeout=15):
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

    print(f"Captured: {len(audio) / frequency:.2f}s")

    if len(audio) > 0:
        # Convert float32 (-1.0 to 1.0) to int16 for speech_recognition
        audio_int16 = (np.clip(audio, -1.0, 1.0) * 32767).astype(np.int16)
        audio_obj = sr.AudioData(audio_int16.tobytes(), frequency, 2)

        recognizer = sr.Recognizer()
        try:
            print("Recognizing...")
            query = recognizer.recognize_google(audio_obj, language='en-in')
            print(f"User: {query}\n")
            return query
        except sr.UnknownValueError:
            print("Could not recognize audio.")
        except sr.RequestError as e:
            print(f"Recognition service error: {e}")