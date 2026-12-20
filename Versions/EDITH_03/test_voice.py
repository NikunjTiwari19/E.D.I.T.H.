import pyttsx3

def speak(text):
    engine = pyttsx3.init('sapi5')

    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()

    engine.stop()
    del engine


speak("Hello, I am Edith.")
speak("I can respond to your commands.")
speak("My voice output is working correctly.")