import speech_recognition as sr
import pyttsx3

class VoiceBot:
    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source)
            return r.recognize_google(audio)

    def execute(self, command):
        if "time" in command: self.speak("I cannot see a clock, but you are doing great!")
        elif "hello" in command: self.speak("Hello human!")
        else: self.speak("Command not recognized.")

def main():
    bot = VoiceBot()
    try:
        cmd = bot.listen().lower()
        print(f"You said: {cmd}")
        bot.execute(cmd)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
