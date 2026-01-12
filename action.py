import text_to_speech
import speech_to_text
import datetime
import webbrowser
import weather

def Action(data):
    user_data = data.lower()
    

    if "what is your name" in user_data:
        text_to_speech.text_to_speech("My name is Vruk")
        return "My name is Vruk"

    elif "hello" in user_data or "hi" in user_data:
        text_to_speech.text_to_speech("Hello, How can I help you?")
        return "Hello, How can I help you?"

    elif "good morning" in user_data:
        text_to_speech.text_to_speech("Good morning, Have a nice day")
        return "Good morning, Have a nice day"

    elif "time now" in user_data or "what time" in user_data:
        current_time = datetime.datetime.now()
        Time = f"{current_time.hour} Hours {current_time.minute} Mins"
        text_to_speech.text_to_speech(Time)
        return Time

    elif "shutdown" in user_data or "turn off" in user_data:
        text_to_speech.text_to_speech("Ok. Goodbye!")
        return "Ok. Goodbye!"

    elif "play music" in user_data or "open spotify" in user_data:
        webbrowser.open("https://open.spotify.com/")
        text_to_speech.text_to_speech("Here's your music. Enjoy!")
        return "Here's your music. Enjoy!"

    elif "play video" in user_data or "open youtube" in user_data:
        webbrowser.open("https://www.youtube.com/")
        text_to_speech.text_to_speech("Here's your video. Enjoy!")
        return "Here's your video. Enjoy!"

    elif "open google" in user_data or "search google" in user_data:
        webbrowser.open("https://www.google.com/")
        text_to_speech.text_to_speech("Here's your google. Enjoy!")
        return "Here's your google. Enjoy!"

    elif "what's the weather" in user_data or "weather" in user_data:
        answer = weather.weather("8a16fda8518bee85dda51d570d9d607e", "Panchgani")
        text_to_speech.text_to_speech(answer)
        return answer

    elif "open ChatGPT" in user_data or "search ChatGPT" in user_data:
        webbrowser.open("https://chatgpt.com/")
        text_to_speech.text_to_speech("Here's your ChatGPT. Enjoy!")
        return "Here's your ChatGPT. Enjoy!"

    elif "open Claude" in user_data or "search Claude" in user_data:
        webbrowser.open("https://claude.ai/")
        text_to_speech.text_to_speech("Here's your Claude. Enjoy!")
        return "Here's your Claude. Enjoy!"

    elif "open Nano Banana" in user_data or "search Nano Banana" in user_data:
        webbrowser.open("https://nano-banana.com/")
        text_to_speech.text_to_speech("Here's your Nano Banana. Enjoy!")
        return "Here's your Nano Banana. Enjoy!"

    elif "open synthesia" in user_data or "search synthesia" in user_data:
        webbrowser.open("https://synthesia.io/")
        text_to_speech.text_to_speech("Here's your Synthesia. Enjoy!")
        return "Here's your Synthesia. Enjoy!"

    elif "open Manus" in user_data or "search Manus" in user_data:
        webbrowser.open("https://manus.ai/")
        text_to_speech.text_to_speech("Here's your Manus. Enjoy!")
        return "Here's your Manus. Enjoy!"

    elif "open Cursor" in user_data or "search Cursor" in user_data:
        webbrowser.open("https://cursor.sh/")
        text_to_speech.text_to_speech("Here's your Cursor. Enjoy!")
        return "Here's your Cursor. Enjoy!"

    else:
        text_to_speech.text_to_speech("I am not able to understand what you said.")
        return "I am not able to understand what you said."

if __name__ == "__main__":
    Action()
