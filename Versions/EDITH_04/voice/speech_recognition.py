import speech_recognition as sr
import numpy as np

def speech_rec(audio,frequency,):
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