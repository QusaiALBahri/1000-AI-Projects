# NoiseCanceller (Intermediate)

## Overview
An audio processing tool that removes stationary background noise from a recording using Spectral Gating.

## Tech Stack
- **Library:** Librosa (Audio Analysis)
- **Processing:** NumPy, SciPy
- **Output:** SoundFile

## Installation
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Place a file named `noisy_audio.wav` in the root directory.
2. Run the script:
   ```bash
   python main.py
   ```

## AI Tutorial: Frequency Domain & Spectral Gating
### Time Domain vs. Frequency Domain
Standard audio files are in the **Time Domain**. We use the **Short-Time Fourier Transform (STFT)** to break the audio into a "spectrogram"—a map of which frequencies are present at what time.

### How Spectral Gating Works:
1. **Noise Profiling:** The algorithm looks at a quiet part of the audio to see which frequencies are constantly present.
2. **The Mask:** If a frequency's volume is only slightly above the noise floor, it is silenced.
3. **Reconstruction:** Using the **Inverse STFT (iSTFT)**, the cleaned frequency map is converted back into a waveform.
