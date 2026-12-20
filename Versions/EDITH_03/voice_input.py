import speech_recognition as sr
import sounddevice as sd

def listen():
    """Listen to audio using sounddevice and transcribe with Google Speech Recognition."""
    recognizer = sr.Recognizer()
    frequency = 16000  # Recommended for Google STT
    duration = 5  # seconds of listening

    print("Listening...")
    audio_data = sd.rec(int(duration * frequency), samplerate=frequency, channels=1, dtype='int16')
    sd.wait()

    audio_bytes = audio_data.tobytes()
    audio_obj = sr.AudioData(audio_bytes, frequency, 2)  # 2 bytes per sample

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio_obj, language='en-in')
        print(f"User: {query}\n")
        return query
    except Exception as e:
        print("Recognition error:", e)
        return None
