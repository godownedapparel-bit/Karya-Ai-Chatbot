import google.generativeai as genai
from dotenv import load_dotenv
import os
from datetime import datetime
import speech_recognition as sr
import pyttsx3


def main():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set")

    genai.configure(api_key=api_key)
    print("API KEY IS FINEEEEE")

    today = datetime.now().strftime("%A, %B %d, %Y")

    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        system_instruction=f"You are an AI named Kayra. The current date is {today}. The person you’re talking to is the user. Respond like a friendly assistant.",
    )

    chat = model.start_chat()
    recognizer = sr.Recognizer()
    engine = pyttsx3.init()

    print("🎤 Kayra is listening... Say something! (say 'exit' to quit)\n")

    while True:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)

        try:
            user_input = recognizer.recognize_google(audio)
            print(f"You: {user_input}")
        except sr.UnknownValueError:
            print("Kayra: Sorry, I didn’t catch that.")
            continue
        except sr.RequestError:
            print("Kayra: Speech service error.")
            continue

        if user_input.lower() == "exit":
            print("Exiting chat. Goodbye!")
            break

        response = chat.send_message(user_input)
        print(f"Kayra: {response.text}\n")
        engine.say(response.text)
        engine.runAndWait()


if __name__ == "__main__":
    main()
