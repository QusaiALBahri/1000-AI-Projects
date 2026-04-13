# VoiceToActionBot 🚀

## 📌 Overview
A voice-controlled agent that listens to user commands and responds with speech.

**Difficulty:** Simple
**Target Audience:** Gen X

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** SpeechRecognition, Pyttsx3

## 🚀 Installation
```bash
pip install -r requirements.txt
```
*Note: You may need to install PyAudio separately via `pip install pyaudio`.*

## 💻 Usage
```bash
python main.py
```

## 🎓 AI Tutorial: How it Works
### The Concept
This project combines **STT (Speech-to-Text)** and **TTS (Text-to-Speech)**.

### The Pipeline
1. **Listening:** The `SpeechRecognition` library captures audio from the microphone.
2. **Transcription:** The audio is sent to Google's Speech API to be converted into a text string.
3. **Logic:** The script checks for keywords (like "time" or "hello").
4. **Response:** `Pyttsx3` converts the response text back into an audible voice.

### Key Takeaways
- Voice agents are the primary interface for AI in the home (e.g., Alexa, Siri).
- Real-time audio processing requires handling noise and varying accents.
