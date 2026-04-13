# AIPodcastEditor (Advanced)

## Overview
An automated audio post-production tool that uses OpenAI Whisper to transcribe speech and PyDub to surgically remove "filler words" (um, ah, uh) from a podcast recording.

## Tech Stack
- **Speech-to-Text:** OpenAI Whisper
- **Audio Manipulation:** PyDub
- **Processing:** PyTorch

## Installation
1. Install FFmpeg (Required for PyDub): `sudo apt install ffmpeg` or `choco install ffmpeg`
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python main.py`

## Usage
Place your raw recording as `podcast_raw.wav` in the folder. The script will analyze the audio, find the timestamps of filler words, and export a cleaned version as `podcast_cleaned.wav`.

## AI Tutorial: Advanced Concepts
### 1. Whisper Time-Stamping
Whisper doesn't just provide text; it provides "segments." Each segment contains a `start` and `end` timestamp. By analyzing the text of each segment, we can map specific words to exact milliseconds in the audio file.

### 2. Non-Destructive Audio Slicing
Using PyDub, we treat the audio as a sequence of milliseconds. Instead of trying to "erase" a word, we identify the "good" segments and concatenate them into a new audio object, ensuring a seamless transition.

### 3. Filler Word Heuristics
To avoid accidentally cutting out meaningful words, the editor uses a heuristic: a segment is only removed if it contains a filler word AND its duration is less than 1 second.
