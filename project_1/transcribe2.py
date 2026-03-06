import speech_recognition as sr
from pydub import AudioSegment
import os

# STEP 1: Force-convert the audio to a standard 16kHz Mono WAV
# This effectively "re-writes" the timeline so 0:00 is actually 0:00
audio = AudioSegment.from_file("job1.wav")
audio = audio.set_channels(1).set_frame_rate(16000)
audio.export("temp_fixed.wav", format="wav")

recognizer = sr.Recognizer()

# STEP 2: Transcribe the fixed file
with sr.AudioFile("temp_fixed.wav") as source:
    # No offset, just record the whole thing
    audio_data = recognizer.record(source)

try:
    # Use Google for better accuracy
    text = recognizer.recognize_google(audio_data)
    print("--- TRANSCRIPTION START ---")
    print(text)
    print("--- TRANSCRIPTION END ---")
except Exception as e:
    print(f"Error: {e}")

# Cleanup
if os.path.exists("temp_fixed.wav"):
    os.remove("temp_fixed.wav")