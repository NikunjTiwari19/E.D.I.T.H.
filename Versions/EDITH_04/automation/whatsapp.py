import pywhatkit as pwk


def send_whatsapp_message(receiver_phone_number, message, hour, minute):
    try:
        receiver_phone_number = "+91" + receiver_phone_number
        pwk.sendwhatmsg(receiver_phone_number, message, hour, minute)
        return "WhatsApp message sent successfully."
    except Exception as e:
        return f"Failed to send WhatsApp message. Error: {str(e)}"