from automation.browser import open_application, search_wikipedia
from automation.whatsapp import send_whatsapp_message
from automation.calendar import show_calendar, get_date_time
from automation.calculator  import calculator
from automation.jokes import get_random_joke, tell_joke
from automation.media import play_music, play_video
from voice.speak import speak
from voice.listen import listen

def process_command(query):
    
    query = query.lower().strip()
    
    if 'date' in query or 'time' in query:
        return get_date_time(query)
        
    elif 'calculate' in query:
        speak("Sure! Please provide the expression.")
        expression = listen()
        if expression:
            return calculator(expression)
        
        return "I couldn't understand the expression"

    elif 'calendar' in query:
        speak("Sure! Please provide the year and month.")
        try:
            year = listen()
            month = listen()
            return show_calendar(year, month)
        except ValueError:
            return "Invalid input."

    elif 'launch' in query or 'open' in query:
        app_name = query
        if app_name:
            open_application(app_name)
            return "Your application has been opened."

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

    elif 'message' in query:
        speak("Sure! Please provide the receiver's phone number, the message, and the time to send it.")
        
        receiver_phone_number = listen()
        message = listen()
        time_input = listen()
        try:
            hour, minute = map(int, time_input.split(":"))
            return send_whatsapp_message(receiver_phone_number, message, hour, minute)
        except:
            return "Invalid time format."

    elif 'search wikipedia' in query:
        speak("Sure! What would you like to search?")
        search_query = listen()
        if search_query:
            return search_wikipedia(search_query)

    elif 'joke' in query:
        return tell_joke()
        
    else:
        return "Sorry, I didn't understand that. Can you please repeat?"
