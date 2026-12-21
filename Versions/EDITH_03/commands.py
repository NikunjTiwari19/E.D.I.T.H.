import webbrowser as web
import calendar
import wikipedia as wiki
import requests
import pywhatkit as pwk
import datetime 
from voice_output import speak


def get_date_time(query):
    now = datetime.datetime.now()
    date_str = now.strftime("%A, %d %B %Y")
    time_str = now.strftime("%I:%M %p")
    if "date" in query and "time" in query:
        return f"Today is {date_str}. and the time is {time_str}."
    elif "date" in query:
        return f"Today is {date_str}."
    elif "time" in query:
        return f"Current time is {time_str}."


def greet_user():
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12:
        speak("Good morning Sir!")
    elif 12 <= hour < 17:
        speak("Good afternoon Sir!")
    else:
        speak("Good evening Sir!")


def calculator(query):
    try:
        result = eval(query)
        return f"The result is: {result}"
    except Exception:
        return "Sorry, I couldn't perform the calculation."


def show_calendar(year, month):
    try:
        return calendar.month(year, month)
    except Exception:
        return "Sorry, I couldn't display the calendar."


def open_application(app_name):
    applications = {
                    "google" : "https://www.google.com",
                    "youtube" : "https://www.youtube.com",
                    "whatsapp" : "https://web.whatsapp.com",
                    "instagram" : "https://instagram.com"
                    }
    app_name = app_name.lower()
    
    for app in applications:
        if app in app_name:
            web.open(applications[app])
            return True
    else:
        speak("Application not found or not supported.")


def play_music(song_path):
    web.open(song_path)


def play_video(video_path):
    web.open(video_path)


def send_whatsapp_message(receiver_phone_number, message, hour, minute):
    try:
        receiver_phone_number = "+91" + receiver_phone_number
        pwk.sendwhatmsg(receiver_phone_number, message, hour, minute)
        return "WhatsApp message sent successfully."
    except Exception as e:
        return f"Failed to send WhatsApp message. Error: {str(e)}"


def search_wikipedia(query):
    try:
        summary = wiki.summary(query, sentences=2)
        return summary
    except wiki.exceptions.PageError:
        return "Page not found."
    except wiki.exceptions.DisambiguationError as e:
        return f"Ambiguous search. Did you mean one of these? {e.options}"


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
