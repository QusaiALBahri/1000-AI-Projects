import os
import whisper
from pydub import AudioSegment
from pydub.silence import split_on_silence

class AIPodcastEditor:
    def __init__(self, model_size="base"):
        print("Loading Whisper Model...")
        self.model = whisper.load_model(model_size)
        self.filler_words = ["um", "uh", "ah", "err", "like", "you know"]

    def transcribe_with_timestamps(self, audio_path: str):
        """Transcribes audio and returns segments with start/end times."""
        result = self.model.transcribe(audio_path, verbose=False)
        return result['segments']

    def remove_filler_words(self, audio_path: str, output_path: str):
        """Identifies filler words via transcription and cuts them from audio."""
        segments = self.transcribe_with_timestamps(audio_path)
        audio = AudioSegment.from_file(audio_path)
        
        keep_intervals = []
        last_end = 0
        
        for seg in segments:
            text = seg['text'].lower().strip()
            start = seg['start'] * 1000 
            end = seg['end'] * 1000
            
            is_filler = any(word in text for word in self.filler_words)
            if is_filler and (end - start) < 1000:
                keep_intervals.append((last_end, start))
                last_end = end 
            else:
                keep_intervals.append((last_end, end))
                last_end = end

        final_audio = AudioSegment.empty()
        for start, end in keep_intervals:
            final_audio += audio[start:end]
            
        final_audio.export(output_path, format="wav")
        print(f"Edited audio saved to {output_path}")

if __name__ == "__main__":
    editor = AIPodcastEditor()
    input_file = "podcast_raw.wav"
    output_file = "podcast_cleaned.wav"
    
    if os.path.exists(input_file):
        editor.remove_filler_words(input_file, output_file)
    else:
        print("Please provide a podcast_raw.wav file.")
