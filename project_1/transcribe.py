# from speech_recognition import Recognizer, AudioFile
from pydub import AudioSegment
import speech_recognition as sr

# 1. Force the audio to a standard format (Mono, 16000Hz)
audio = AudioSegment.from_file("job1.wav")
audio = audio.set_channels(1).set_frame_rate(16000)
audio.export("fixed_audio.wav", format="wav")

recognizer = sr.Recognizer()

with sr.AudioFile('fixed_audio.wav') as source:
    audio_data = recognizer.record(source, offset=0, duration=30)

try:
    text = recognizer.recognize_sphinx(audio_data)
    print("Transcription: ", text)
except sr.UnknownValueError:
    print("Google Speech Recognition could not understand audio")
except sr.RequestError as e:
    print(f"Could not request results from Google Speech Recognition service; {e}")