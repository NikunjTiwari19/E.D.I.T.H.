import datetime
from voice.speak import speak

def greet_user():
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12:
        speak("Good morning Sir!")
    elif 12 <= hour < 17:
        speak("Good afternoon Sir!")
    else:
        speak("Good evening Sir!")