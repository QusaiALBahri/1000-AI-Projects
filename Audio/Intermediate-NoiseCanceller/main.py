import numpy as np
import librosa
import soundfile as sf

class NoiseCanceller:
    def __init__(self, noise_threshold=0.1):
        self.threshold = noise_threshold

    def reduce_noise(self, audio_path, output_path):
        y, sr = librosa.load(audio_path, sr=None)
        
        # 1. Short-Time Fourier Transform (STFT)
        stft = librosa.stft(y)
        magnitude, phase = librosa.magphase(stft)
        
        # 2. Noise Estimation
        noise_sample = magnitude[:, :int(sr * 0.5 / 512)] 
        noise_mean = np.mean(noise_sample, axis=1, keepdims=True)
        
        # 3. Spectral Gating
        mask = magnitude > (noise_mean + self.threshold)
        magnitude_clean = magnitude * mask
        
        # 4. Inverse STFT
        stft_clean = magnitude_clean * phase
        y_clean = librosa.istft(stft_clean)
        
        sf.write(output_path, y_clean, sr)
        print(f"Cleaned audio saved to {output_path}")

if __name__ == "__main__":
    canceller = NoiseCanceller(noise_threshold=0.05)
    try:
        canceller.reduce_noise("noisy_audio.wav", "cleaned_audio.wav")
    except FileNotFoundError:
        print("Please provide a 'noisy_audio.wav' file.")
