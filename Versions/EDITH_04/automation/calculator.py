import ast,operator

def calculator(query):
    try:
        result = eval(query)
        return f"The result is: {result}"
    except Exception:
        return "Sorry, I couldn't perform the calculation."