# pip install openai-whisper
import whisper
import os

def transcribe_folder(folder_path):
    model = whisper.load_model("base")
    for file in os.listdir(folder_path):
        if file.endswith(".wav"):
            print(f"Transcribing {file}...")
            result = model.transcribe(os.path.join(folder_path, file))
            # Save to a text file with the same name
            with open(f"{file}.txt", "w") as f:
                f.write(result["text"])

# Example usage for your project
transcribe_folder("./audio_files")