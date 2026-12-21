import requests
from voice.speak import speak


def get_random_joke():
    try:
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        joke_data = response.json()
        return f"{joke_data['setup']} {joke_data['punchline']}"
    except requests.exceptions.RequestException:
        return "Failed to fetch a joke. Please try again later."


def tell_joke():
    joke = get_random_joke()
    speak("Sure! Here's a joke for you:")
    speak(joke)
