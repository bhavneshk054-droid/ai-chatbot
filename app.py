from ollama import chat
from datetime import datetime
import subprocess
import webbrowser
import speech_recognition as sr

print("=" * 50)
print("🤖 Welcome to My AI Chatbot")
print("Type 'exit' to quit")
print("=" * 50)

def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        print("🔄 Recognizing...")
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command

    except sr.UnknownValueError:
        print("AI: Sorry, I couldn't understand.")
        return ""

    except sr.RequestError:
        print("AI: Speech recognition service is unavailable.")
        return ""

while True:
    choice = input("\nType (t) for text or (v) for voice: ").lower()

    if choice == "v":
       user_input = take_command()
    else:
       user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if "time" in user_input.lower():
        current_time = datetime.now().strftime("%I:%M %p")
        print("\nAI: The current time is", current_time)
        continue

    if "open notepad" in user_input.lower():
        subprocess.Popen("notepad.exe")
        print("\nAI: Opening Notepad...")
        continue

    if "open paint" in user_input.lower():
        subprocess.Popen("mspaint.exe")
        print("\nAI: Opening Paint...")
        continue
    # Open Google
    if "open google" in user_input.lower():
        webbrowser.open("https://www.google.com")
        print("\nAI: Opening Google...")
        continue

# Open YouTube
    if "open youtube" in user_input.lower():
       webbrowser.open("https://www.youtube.com")
       print("\nAI: Opening YouTube...")
       continue

# Open ChatGPT
    if "open chatgpt" in user_input.lower():
       webbrowser.open("https://chatgpt.com")
       print("\nAI: Opening ChatGPT...")
       continue

# Open GitHub
    if "open github" in user_input.lower():
       webbrowser.open("https://github.com")
       print("\nAI: Opening GitHub...")
       continue

    response = chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": user_input,
            }
        ],
    )

    print("\nAI:", response["message"]["content"])

