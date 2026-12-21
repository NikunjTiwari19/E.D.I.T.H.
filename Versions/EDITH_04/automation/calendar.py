import calendar
import datetime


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


def show_calendar(year, month):
    try:
        return calendar.month(year, month)
    except Exception:
        return "Sorry, I couldn't display the calendar."