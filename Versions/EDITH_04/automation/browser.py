import webbrowser as web
import wikipedia as wiki
from voice.speak import speak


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
        
def search_wikipedia(query):
    try:
        summary = wiki.summary(query, sentences=2)
        return summary
    except wiki.exceptions.PageError:
        return "Page not found."
    except wiki.exceptions.DisambiguationError as e:
        return f"Ambiguous search. Did you mean one of these? {e.options}"