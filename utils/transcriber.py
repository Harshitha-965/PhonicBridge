import whisper
import os

model = whisper.load_model("tiny")

def transcribe_chunks(chunks_folder):
    full_text = ""

    for file in sorted(os.listdir(chunks_folder)):
        if file.endswith(".mp3"):
            path = os.path.join(chunks_folder, file)

            print("Processing:", file)

            result = model.transcribe(path)
            full_text += result["text"] + " "

    return full_text