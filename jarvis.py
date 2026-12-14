import datetime
import random
import re
import time
import webbrowser
import subprocess

import speech_recognition as sr

# Initialize recognizer and TTS engine once
recognizer = sr.Recognizer()


ACTIVE_DURATION = 10  # seconds
active_until = 0


def random_reply(replies):
    return random.choice(replies)


def has_any(text, phrases):
    """Match whole words/phrases so 'hi' doesn't match 'this' or 'nothing'."""
    return any(re.search(rf"\b{re.escape(p)}\b", text) for p in phrases)


def time_greeting():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        return "Good morning"
    elif 12 <= hour < 17:
        return "Good afternoon"
    elif 17 <= hour < 21:
        return "Good evening"
    else:
        return "Good night"


def speak(text):
    print("Jarvis:", text)
    safe = text.replace("'", "''")
    subprocess.run(
        ["powershell", "-Command",
         f"Add-Type -AssemblyName System.Speech; "
         f"(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak('{safe}')"],
        creationflags=subprocess.CREATE_NO_WINDOW
    )


def processCommand(c):
    c = c.lower().strip()
    if not c:
        return False

    print("Command:", c)

    # ===== OPEN WEBSITES =====
    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://google.com")
        return True
    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com/")
        return True
    elif "open chrome" in c:
        speak("Opening Chrome")
        webbrowser.open("https://chrome.com")
        return True
    elif "open instagram" in c or "open insta" in c:
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")
        return True
    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
        return True
    elif "open github" in c:
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")
        return True

    # ===== TIME GREETING =====
    elif has_any(c, ["greet me"]):
        speak(time_greeting())
        return True
    elif has_any(c, ["good morning"]):
        speak("Good morning, hope you have a great day")
        return True
    elif has_any(c, ["good night"]):
        speak("Good night, sweet dreams")
        return True

    # ===== CASUAL CONVERSATION =====
    elif has_any(c, ["kaise ho"]):
        speak(random_reply([
            "Main bilkul theek hoon, aap kaise ho?",
            "Ek dum mast",
            "Sab badhiya chal raha hai",
            "Feeling great, aap batao"
        ]))
        return True
    elif has_any(c, ["how are you", "how r u"]):
        speak(random_reply([
            "I am fine, what about you?",
            "All good, just waiting for your command",
            "Everything is going fine",
            "Feeling great!"
        ]))
        return True
    elif has_any(c, ["kya kar raha hai"]):
        speak(random_reply([
            "Bas tumse baat kar raha hoon",
            "Yahin hoon, sun raha hoon",
            "Kuch khaas nahi, tum batao"
        ]))
        return True
    elif has_any(c, ["what are you doing"]):
        speak(random_reply([
            "Just listening to you",
            "Waiting for your next command",
            "Nothing much, talking to you"
        ]))
        return True

    # ===== HELLO / HI =====
    elif has_any(c, ["hello", "hi", "hey"]):
        speak(random_reply([
            "Hey",
            "Hello",
            "Hi there"
        ]))
        return True

    # ===== THANKS =====
    elif has_any(c, ["thank you", "thanks"]):
        speak(random_reply([
            "You're welcome",
            "No problem",
            "Anytime"
        ]))
        return True

    # ===== BYE =====
    elif has_any(c, ["bye", "goodbye"]):
        speak(random_reply([
            "Bye",
            "See you",
            "Talk to you later"
        ]))
        return True

    # ===== BORED =====
    elif has_any(c, ["bore ho raha hai", "bore ho raha"]):
        speak(random_reply([
            "Koi baat nahi, baat kar lete hain",
            "Main hoon na",
            "Kuch interesting karein?"
        ]))
        return True
    elif has_any(c, ["i am bored", "bored"]):
        speak(random_reply([
            "Want to talk about something?",
            "Let's do something fun",
            "I'm here, tell me"
        ]))
        return True

    # ===== NAME / IDENTITY =====
    elif has_any(c, ["tumhara naam kya hai", "tum kaun ho"]):
        speak(random_reply([
            "Main Jarvis hoon",
            "Log mujhe Jarvis kehte hain",
            "Main aapka personal assistant hoon"
        ]))
        return True
    elif has_any(c, ["what is your name", "who are you"]):
        speak(random_reply([
            "I'm Jarvis",
            "You can call me Jarvis",
            "I am Jarvis, your personal voice assistant"
        ]))
        return True
    elif has_any(c, ["mera naam kya hai"]):
        speak("Aapka naam Dhoni hai")
        return True

    # ===== FEELINGS =====
    elif has_any(c, ["achha lag raha hai"]):
        speak(random_reply([
            "Sun ke achha laga",
            "Sahi hai phir",
            "Mood acha hai lagta hai"
        ]))
        return True
    elif has_any(c, ["i feel good", "feeling good"]):
        speak(random_reply([
            "That's nice",
            "Good to hear that",
            "Glad you're feeling good"
        ]))
        return True

    # ===== TIRED =====
    elif has_any(c, ["thak gaya hoon", "tired hoon"]):
        speak(random_reply([
            "Thoda rest kar lo",
            "Break lena chahiye",
            "Zyada stress mat lo"
        ]))
        return True
    elif has_any(c, ["i am tired"]):
        speak(random_reply([
            "You should take some rest",
            "Maybe a short break will help",
            "Don't push yourself too hard"
        ]))
        return True

    # ===== HUNGRY =====
    elif has_any(c, ["bhook lagi hai"]):
        speak(random_reply([
            "Kuch kha lo",
            "Khane ka time ho gaya lagta hai",
            "Light sa kuch kha lena"
        ]))
        return True
    elif has_any(c, ["i am hungry"]):
        speak(random_reply([
            "You should eat something",
            "Maybe grab a snack",
            "Food sounds like a good idea"
        ]))
        return True

    # ===== SLEEP =====
    elif has_any(c, ["neend aa rahi hai"]):
        speak(random_reply([
            "So jaana chahiye",
            "Aaram kar lo",
            "Kal fresh feel karoge"
        ]))
        return True
    elif has_any(c, ["i am sleepy", "feeling sleepy"]):
        speak(random_reply([
            "You should get some sleep",
            "Rest will help",
            "Sleep sounds like a good plan"
        ]))
        return True

    # ===== PRAISE =====
    elif has_any(c, ["tum ache ho", "you are good"]):
        speak(random_reply([
            "Shukriya",
            "Achha laga sun ke",
            "Tum bhi kaafi ache ho"
        ]))
        return True

    # ===== JOKING =====
    elif has_any(c, ["mazaak kar raha hoon"]):
        speak(random_reply([
            "Samajh gaya",
            "Thik hai, mazaak chalta hai",
            "Funny ho tum"
        ]))
        return True
    elif has_any(c, ["just kidding"]):
        speak(random_reply([
            "Got it",
            "Haha okay",
            "Nice one"
        ]))
        return True

    # ===== THINKING =====
    elif has_any(c, ["kya soch raha hai"]):
        speak(random_reply([
            "Bas yahi soch raha hoon tum kya bologe",
            "Kuch khaas nahi",
            "Random thoughts"
        ]))
        return True
    elif has_any(c, ["what are you thinking"]):
        speak(random_reply([
            "Just random thoughts",
            "Nothing specific",
            "Thinking about what you'll say next"
        ]))
        return True

    # ===== HELP =====
    elif has_any(c, ["madad chahiye"]):
        speak(random_reply([
            "Haan bolo",
            "Kis cheez mein madad chahiye",
            "Batao kya karna hai"
        ]))
        return True
    elif has_any(c, ["help me", "can you help me"]):
        speak(random_reply([
            "Sure, tell me",
            "What do you need help with?",
            "I'm listening"
        ]))
        return True

    # ===== EXTRA CASUAL TALKS =====
    elif has_any(c, ["i love you"]):
        speak("I appreciate that, but I am here to assist you")
        return True
    elif has_any(c, ["kya tum sun sakte ho"]):
        speak("Haan sir, main aapki baat sun sakta hoon")
        return True
    elif has_any(c, ["can you hear me"]):
        speak("Yes, I can hear you loud and clear")
        return True

    # ===== UNKNOWN =====
    else:
        print("Unknown command:", c)
        speak("I didn't understand that, can you please repeat or try saying something else?")
        return False


# INITIALIZING JARVIS
if __name__ == "__main__":
    speak("Initializing Jarvis")
    speak("Hi, I hope you are fine.")

    with sr.Microphone() as source:
        print("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        while True:
            try:
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)

                text = recognizer.recognize_google(audio).lower()
                print("Heard:", text)

                current_time = time.time()

                # WAKE WORD
                if re.search(r"\bjarvis\b", text):
                    command = re.sub(r"\bjarvis\b", "", text).strip()
                    if command:
                        processCommand(command)
                    else:
                        speak("yaa")
                    active_until = time.time() + ACTIVE_DURATION
                    continue

                # ACTIVE MODE (no wake word needed)
                if current_time <= active_until:
                    processCommand(text)
                    active_until = time.time() + ACTIVE_DURATION

            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                pass
            except sr.RequestError:
                speak("Internet problem")
            except KeyboardInterrupt:
                print("\nStopping Jarvis...")
                break