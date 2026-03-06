import speech_recognition as sr

recognizer = sr.Recognizer()

# Load the file we just tested
with sr.AudioFile('chunk_test.wav') as source:
    # 1. Calibrate for 1 second to handle the specific noise floor of this file
    recognizer.adjust_for_ambient_noise(source, duration=1)
    
    # 2. Record the whole thing
    audio_data = recognizer.record(source)

try:
    # We add a hint to Google that we are expecting English
    text = recognizer.recognize_google(audio_data, language="en-US")
    print("--- TRANSCRIPTION ---")
    print(text)
except Exception as e:
    print(f"Error: {e}")