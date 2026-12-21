from voice.speak import speak
from voice.listen import listen
from backend.command_processor import process_command
from automation.greetings import greet_user


def start_assistant():
    greet_user()
    
    while True:        
        query = listen()
        
        if query:
            
            if query.lower().strip() == "exit":
                speak("Goodbye!")
                break
            
            response = process_command(query)
            
            if response:
                speak(response)

if __name__ == "__main__":
    start_assistant()
