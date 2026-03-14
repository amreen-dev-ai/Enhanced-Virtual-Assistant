import tkinter as tk
from tkinter.scrolledtext import ScrolledText
import speech_recognition as sr
import pyttsx3
import webbrowser
import wikipedia
import threading
from datetime import datetime
import os
import platform
import subprocess

# ---------------------
# Initialize engines
# ---------------------
engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture voice command"""
    with sr.Microphone() as source:
        try:
            chat_box.insert(tk.END, "\n[System] Listening...\n")
            chat_box.see(tk.END)
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
            command = recognizer.recognize_google(audio)
            chat_box.insert(tk.END, f"You (voice): {command}\n")
            chat_box.see(tk.END)
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return None
        except sr.RequestError:
            speak("Network issue.")
            return None

def open_app(app_name):
    """Open common apps based on OS"""
    system = platform.system()
    try:
        if system == "Windows":
            if app_name == "notepad":
                os.system("notepad")
            elif app_name == "calculator":
                os.system("calc")
            elif app_name == "paint":
                os.system("mspaint")
            else:
                return f"App {app_name} not supported yet."
        elif system == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", app_name])
        else:  # Linux
            subprocess.Popen([app_name])
        return f"Opening {app_name}..."
    except Exception:
        return f"Sorry, I couldn't open {app_name}."

def respond_to_command(command):
    """Handle text/voice commands"""
    if not command:
        return "Please say or type something."

    if "wikipedia" in command:
        try:
            speak("Searching Wikipedia...")
            result = wikipedia.summary(command.replace("wikipedia", ""), sentences=2)
            return result
        except wikipedia.exceptions.DisambiguationError:
            return "That topic has multiple results, please be specific."
        except wikipedia.exceptions.PageError:
            return "Sorry, I could not find any information on that."

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google..."

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube..."

    elif "time" in command:
        now = datetime.now().strftime("%I:%M %p")
        return f"The time is {now}"

    elif "open notepad" in command:
        return open_app("notepad")

    elif "open calculator" in command:
        return open_app("calculator")

    elif "open paint" in command:
        return open_app("paint")

    elif "exit" in command or "stop" in command or "quit" in command:
        root.quit()

    else:
        return "I am not sure how to help with that."

# ---------------------
# GUI Functions
# ---------------------
def send_text_command():
    command = entry.get().strip()
    if command:
        chat_box.insert(tk.END, f"You (text): {command}\n")
        chat_box.see(tk.END)
        entry.delete(0, tk.END)
        response = respond_to_command(command)
        chat_box.insert(tk.END, f"Assistant: {response}\n")
        chat_box.see(tk.END)
        speak(response)

def send_voice_command():
    def worker():
        command = listen()
        if command:
            response = respond_to_command(command)
            chat_box.insert(tk.END, f"Assistant: {response}\n")
            chat_box.see(tk.END)
            speak(response)
    threading.Thread(target=worker).start()

def clear_chat():
    chat_box.delete('1.0', tk.END)

def exit_assistant():
    root.quit()

# ---------------------
# GUI Setup
# ---------------------
root = tk.Tk()
root.title("Desktop AI Assistant")
root.geometry("600x500")

chat_box = ScrolledText(root, wrap=tk.WORD, state="normal", font=("Arial", 12))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

entry_frame = tk.Frame(root)
entry_frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(entry_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
entry.bind("<Return>", lambda event: send_text_command())

send_button = tk.Button(entry_frame, text="Send", width=10, command=send_text_command)
send_button.pack(side=tk.LEFT, padx=(0,5))

voice_button = tk.Button(entry_frame, text="🎤 Speak", width=10, command=send_voice_command)
voice_button.pack(side=tk.LEFT, padx=(0,5))

clear_button = tk.Button(entry_frame, text="Clear Chat", width=10, command=clear_chat)
clear_button.pack(side=tk.LEFT, padx=(0,5))

exit_button = tk.Button(entry_frame, text="Exit", width=10, command=exit_assistant)
exit_button.pack(side=tk.LEFT)

# Greet the user
chat_box.insert(tk.END, "Assistant: Hello Amreen! How can I help you?\n")
speak("Hello Amreen! How can I help you?")

root.mainloop()

