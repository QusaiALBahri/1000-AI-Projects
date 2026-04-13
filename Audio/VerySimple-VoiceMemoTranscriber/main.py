import whisper
import os

class Transcriber:
    def __init__(self):
        # Loads the 'base' model which is a good balance of speed and accuracy
        self.model = whisper.load_model("base")

    def transcribe(self, file_path):
        if not os.path.exists(file_path):
            return "Audio file not found."
        result = self.model.transcribe(file_path)
        return result["text"]

def main():
    t = Transcriber()
    # Ensure 'memo.wav' exists in the folder to test
    print(f"Transcription: {t.transcribe('memo.wav')}")

if __name__ == "__main__":
    main()
