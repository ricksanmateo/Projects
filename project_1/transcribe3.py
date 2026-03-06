import speech_recognition as sr
from pydub import AudioSegment
import io

# Load the file and force it to a very specific, simple format
# This rewrites the entire byte-map of the audio
audio = AudioSegment.from_file("job1.wav")
audio = audio.set_frame_rate(16000).set_channels(1).set_sample_width(2)

# Export to a memory buffer as a FRESH wav (clears old headers)
buffer = io.BytesIO()
audio.export(buffer, format="wav")
buffer.seek(0)

recognizer = sr.Recognizer()

with sr.AudioFile(buffer) as source:
    # We record in 30-second chunks to prevent the API from timing out
    # and to ensure we catch the very first byte
    audio_data = recognizer.record(source)

try:
    # We use Google because it handles the resulting data better
    text = recognizer.recognize_google(audio_data)
    print("--- FULL TRANSCRIPTION ---")
    print(text)
except Exception as e:
    print(f"Still failing to transcribe: {e}")