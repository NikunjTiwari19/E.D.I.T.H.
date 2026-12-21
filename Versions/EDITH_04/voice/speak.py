import pyttsx3


def speak(text):
    engine = pyttsx3.init('sapi5')

    engine.setProperty(
        'voice',
        r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0'
    )

    engine.setProperty('rate', 200)
    engine.setProperty('volume', 1.0)
    print("EDITH:", text)
    engine.say(text)
    engine.runAndWait()