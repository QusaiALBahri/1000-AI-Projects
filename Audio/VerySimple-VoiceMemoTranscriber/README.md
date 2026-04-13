# VoiceMemoTranscriber 🚀

## 📌 Overview
Converts spoken audio files into written text using OpenAI's state-of-the-art Whisper model.

**Difficulty:** Very Simple
**Target Audience:** Gen X

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Core Libraries:** OpenAI Whisper

## 🚀 Installation
```bash
pip install -r requirements.txt
```
*Note: You may need `ffmpeg` installed on your system for audio processing.*

## 💻 Usage
```bash
python main.py
```

## 🎓 AI Tutorial: How it Works
### The Concept
Whisper is a **Transformer-based** model trained on 680,000 hours of multilingual and multitask supervised data.

### The Pipeline
1. **Audio Encoding:** The audio waveform is converted into a spectrogram.
2. **Encoder:** The model extracts features from the audio.
3. **Decoder:** The model predicts the text tokens that correspond to those audio features.

### Key Takeaways
- Whisper is "robust," meaning it handles background noise and accents much better than older models.
- Local AI allows for transcription without sending private data to a cloud server.
