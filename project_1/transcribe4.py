import speech_recognition as sr
from pydub import AudioSegment

# 1. Load the file
full_audio = AudioSegment.from_file("job1.wav")

# 2. Physically cut the first 60 seconds (0 to 60,000 milliseconds)
# This forces the "start" to be exactly at the beginning of the file
first_minute = full_audio[:60000] 
first_minute.export("chunk_test.wav", format="wav")

# 3. Transcribe ONLY that chunk
recognizer = sr.Recognizer()
with sr.AudioFile("chunk_test.wav") as source:
    audio_data = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio_data)
    print("--- FIRST 60 SECONDS ---")
    print(text)
except Exception as e:
    print(f"Failed to catch the start: {e}")