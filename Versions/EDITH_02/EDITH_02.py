import sounddevice as sd
import numpy as np
import speech_recognition as sr
import pyttsx3
import datetime
import calendar
import webbrowser
import wikipedia
import requests
import pywhatkit as pwk


# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Speak the given text."""
    engine.say(text)
    engine.runAndWait()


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


def get_date_time():
    now = datetime.datetime.now()
    date_str = now.strftime("%A, %d %B %Y")
    time_str = now.strftime("%I:%M %p")
    return f"Today is {date_str} and the time is {time_str}."


def greet_user():
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12:
        speak("Good morning Sir! I'm Jarvis, your personal assistant. How can I help you today?")
    elif 12 <= hour < 17:
        speak("Good afternoon Sir! I'm Jarvis, your personal assistant. How can I help you today?")
    else:
        speak("Good evening Sir! I'm Jarvis, your personal assistant. How can I help you today?")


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
    app_name = app_name.lower()
    if app_name == "google":
        webbrowser.open("https://www.google.com")
    elif app_name == "whatsapp":
        webbrowser.open("https://web.whatsapp.com")
    elif app_name == "youtube":
        webbrowser.open("https://www.youtube.com")
    else:
        speak("Application not found or not supported.")


def play_music(song_path):
    webbrowser.open(song_path)


def play_video(video_path):
    webbrowser.open(video_path)


def send_whatsapp_message(receiver_phone_number, message, hour, minute):
    try:
        receiver_phone_number = "+91" + receiver_phone_number
        pwk.sendwhatmsg(receiver_phone_number, message, hour, minute)
        return "WhatsApp message sent successfully."
    except Exception as e:
        return f"Failed to send WhatsApp message. Error: {str(e)}"


def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except wikipedia.exceptions.PageError:
        return "Page not found."
    except wikipedia.exceptions.DisambiguationError as e:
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


def main():
    greet_user()

    while True:
        query = listen()

        if query:
            query = query.lower()

            if 'date' in query and 'time' in query:
                speak(get_date_time())

            elif 'calculate' in query:
                speak("Sure! Please provide the expression.")
                expression = listen()
                if expression:
                    speak(calculator(expression))

            elif 'calendar' in query:
                speak("Sure! Please provide the year and month.")
                try:
                    year = int(input("Year: "))
                    month = int(input("Month: "))
                    speak(show_calendar(year, month))
                except ValueError:
                    speak("Invalid input.")

            elif 'open' in query:
                speak("Sure! Which application would you like to open?")
                app_name = listen()
                if app_name:
                    open_application(app_name)

            elif 'play music' in query:
                speak("Sure! Please provide the path to the music file.")
                song_path = listen()
                if song_path:
                    play_music(song_path)

            elif 'play video' in query:
                speak("Sure! Please provide the path to the video file.")
                video_path = listen()
                if video_path:
                    play_video(video_path)

            elif 'send whatsapp message' in query:
                speak("Sure! Please provide the receiver's phone number, the message, and the time to send it.")
                receiver_phone_number = input("Receiver's Phone Number: ")
                message = input("Message: ")
                time_input = input("Time to Send (HH:MM, 24-hour format): ")
                try:
                    hour, minute = map(int, time_input.split(":"))
                    speak(send_whatsapp_message(receiver_phone_number, message, hour, minute))
                except:
                    speak("Invalid time format.")

            elif 'search wikipedia' in query:
                speak("Sure! What would you like to search?")
                search_query = listen()
                if search_query:
                    speak(search_wikipedia(search_query))

            elif 'joke' in query:
                tell_joke()

            elif 'exit' in query or 'goodbye' in query:
                speak("Goodbye! Have a nice day.")
                break

            else:
                speak("Sorry, I didn't understand that. Can you please repeat?")


if __name__ == "__main__":
    main()
