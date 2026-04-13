# TextToSpeechReader (Simple)

## Overview
A simple audio utility that converts written text into spoken words, supporting both real-time playback and file export.

## Tech Stack
- **Language:** Python 3.x
- **Libraries:** `pyttsx3` (Cross-platform TTS library)

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: On Linux, you may need to install `libespeak1` via your package manager.*

## Usage
```bash
python main.py
```

## AI Tutorial: How TTS Works
Text-to-Speech (TTS) systems generally follow these steps:

1. **Text Analysis:** The system cleans the text, expanding abbreviations (e.g., "St." to "Street") and converting numbers to words.
2. **Phonetic Analysis:** The text is converted into **phonemes** (the smallest units of sound in a language).
3. **Prosody Generation:** The AI determines the rhythm, pitch, and intonation to make the speech sound natural rather than robotic.
4. **Waveform Synthesis:** The system uses a digital synthesizer (or pre-recorded voice samples) to generate the actual audio wave that we hear. `pyttsx3` leverages the native speech engines already installed on your OS (SAPI5 on Windows, NSSpeechSynthesizer on macOS).
