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

# Function to speak the text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to user's voice and convert to text
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User: {query}\n")
        return query
    except Exception as e:
        print(e)
        return None

# Function to get the current date and time
def get_date_time():
    now = datetime.datetime.now()
    date_str = now.strftime("%A, %d %B %Y")
    time_str = now.strftime("%I:%M %p")
    return f"Today is {date_str} and the time is {time_str}."

# Function to greet the user based on the time of day
def greet_user():
    now = datetime.datetime.now()
    hour = now.hour
    if 5 <= hour < 12:
        speak("Good morning Sir! I'm Jarvis, Your personal Artificial Assistance, How can I assist you today?")
    elif 12 <= hour < 17:
        speak("Good afternoon Sir! I'm Jarvis, Your personal Artificial Assistance, How can I assist you today?")
    else:
        speak("Good evening Sir! I'm Jarvis, Your personal Artificial Assistance, How can I assist you today?")

# Function to perform basic calculations
def calculator(query):
    try:
        result = eval(query)
        return f"The result is: {result}"
    except Exception as e:
        return "Sorry, I couldn't perform the calculation."

# Function to display a calendar for a specific month and year
def show_calendar(year, month):
    try:
        cal = calendar.month(year, month)
        return cal
    except Exception as e:
        return "Sorry, I couldn't display the calendar."

# Function to open various applications or websites
def open_application(app_name):
    if app_name.lower() == "google":
        webbrowser.open("https://www.google.com")
    elif app_name.lower() == "whatsapp":
        webbrowser.open("https://web.whatsapp.com")
    elif app_name.lower() == "youtube":
        webbrowser.open("https://www.youtube.com")
    else:
        return "Application not found or not supported."

# Function to play music
def play_music(song_path):
    webbrowser.open(song_path)

# Function to play video
def play_video(video_path):
    webbrowser.open(video_path)

# Function to send a WhatsApp message
def send_whatsapp_message(receiver_phone_number, message, hour, minute):
    try:
        # Adding the Indian country code "+91" to the receiver_phone_number
        receiver_phone_number = "+91" + receiver_phone_number

        pwk.sendwhatmsg(receiver_phone_number, message, hour, minute)
        return "WhatsApp message sent successfully."
    except Exception as e:
        return f"Failed to send WhatsApp message. Error: {str(e)}"

# Function to search in Wikipedia
def search_wikipedia(query):
    try:
        summary = wikipedia.summary(query, sentences=2)
        return summary
    except wikipedia.exceptions.PageError:
        return "Page not found."
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Ambiguous search. Did you mean one of these? {e.options}"
# Function to fetch a random joke from the joke API
def get_random_joke():
    try:
        response = requests.get("https://official-joke-api.appspot.com/random_joke")
        joke_data = response.json()
        joke = f"{joke_data['setup']} {joke_data['punchline']}"
        return joke
    except requests.exceptions.RequestException as e:
        return "Failed to fetch a joke. Please try again later."

# Function to tell a random joke
def tell_joke():
    joke = get_random_joke()
    speak("Sure! Here's a joke for you:")
    speak(joke)

# Main program loop
def main():
    greet_user()  # Greet the user based on the time of day
    while True:
        query = listen()

        if query:
            query = query.lower()
            
            # Date and Time
            if 'date' in query and 'time' in query:
                speak(get_date_time())

            # Calculator
            elif 'calculate' in query:
                speak("Sure! Please provide the expression.")
                expression = listen()
                if expression:
                    speak(calculator(expression))

            # Calendar
            elif 'calendar' in query:
                speak("Sure! Please provide the year and month.")
                year = int(input("Year: "))
                month = int(input("Month: "))
                speak(show_calendar(year, month))

            # Open Applications or Websites
            elif 'open' in query:
                speak("Sure! Which application would you like to open?")
                app_name = listen()
                open_application(app_name)

            # Play Music or Video
            elif 'play music' in query:
                speak("Sure! Please provide the path to the music file.")
                song_path = listen()
                play_music(song_path)

            elif 'play video' in query:
                speak("Sure! Please provide the path to the video file.")
                video_path = listen()
                play_video(video_path)

            # Send Whatsapp Messages
            elif 'send whatsapp message' in query:
                speak("Sure! Please provide the receiver's phone number, the message, and the time to send the message (in 24-hour format).")
                receiver_phone_number = input("Receiver's Phone Number: ")
                message = input("Message: ")
                time_input = input("Time to Send (in 24-hour format, e.g., 'hour:minute'): ")
                time_parts = time_input.split(":")
                if len(time_parts) == 2 and time_parts[0].isdigit() and time_parts[1].isdigit():
                    hour, minute = int(time_parts[0]), int(time_parts[1])
                    speak(send_whatsapp_message(receiver_phone_number, message, hour, minute))
                else:
                    speak("Invalid time format. Please provide the time in 24-hour format, e.g., 'hour:minute'.")
                    
            # Search in Wikipedia
            elif 'search wikipedia' in query:
                speak("Sure! What would you like to search?")
                search_query = listen()
                if search_query:
                    speak(search_wikipedia(search_query))

            # Tell a joke
            elif 'tell me a joke' in query or 'joke' in query:
                tell_joke()

            # Quit
            elif 'exit' in query or 'Goodbye' in query:
                speak("Goodbye! Have a nice day.")
                break

            else:
                speak("Sorry, I didn't understand that. Can you please repeat?")
                continue

if __name__ == "__main__":
    main()
