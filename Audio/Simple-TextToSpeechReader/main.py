import pyttsx3
import os

class TTSReader:
    def __init__(self):
        # Initialize the text-to-speech engine
        self.engine = pyttsx3.init()
        
        # Set properties: Speed and Volume
        self.engine.setProperty('rate', 150)    # Speed of speech
        self.engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

    def speak_text(self, text):
        """Prints and speaks the text immediately."""
        print(f"Speaking: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def save_to_file(self, text, filename="output.mp3"):
        """Saves the speech to an audio file."""
        print(f"Saving to {filename}...")
        self.engine.save_to_file(text, filename)
        self.engine.runAndWait()
        print("Done!")

def main():
    reader = TTSReader()
    
    text_to_read = "Hello! Welcome to the AI project repository. This is a simple text to speech reader."
    
    # Option 1: Speak immediately
    reader.speak_text(text_to_read)
    
    # Option 2: Save to file
    reader.save_to_file(text_to_read, "welcome.mp3")

if __name__ == "__main__":
    main()
