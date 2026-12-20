from voice_input import listen
from voice_output import speak
from commands import show_calendar, calculator, get_date_time, open_application, play_music, play_video, send_whatsapp_message,search_wikipedia,tell_joke, greet_user
import database
import authentication

def main():
    greet_user()

    while True:
        query = listen()

        if query:
            query = query.lower().strip()

            if 'date' in query and 'time' in query:
                result = get_date_time()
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
                    speak("I heard " + app_name)
                    open_application(app_name)
                    speak("Your application has been opened.")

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
