from flask import Flask, render_template, request
from utils.downloader import download_youtube_video, download_audio
from utils.chunker import split_audio
from utils.transcriber import transcribe_chunks
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    youtube_url = request.form.get("youtube_url")
    video_file = request.files.get("video_file")

    # 🎬 YOUTUBE FLOW
    if youtube_url and youtube_url.strip() != "":
        print("Downloading video...")
        video_path = download_youtube_video(youtube_url)

        print("Downloading audio...")
        audio_path = download_audio(youtube_url)

        print("Splitting audio into chunks...")
        chunks_folder = split_audio(audio_path)

        print("Transcribing chunks...")
        text = transcribe_chunks(chunks_folder)

        print("Saving transcription...")
        with open(os.path.join(OUTPUT_FOLDER, "transcription.txt"), "w", encoding="utf-8") as f:
            f.write(text)

        return "✅ Full video transcription completed! Check outputs folder."

    # 📁 UPLOADED VIDEO FLOW
    if video_file and video_file.filename != "":
        filepath = os.path.join(UPLOAD_FOLDER, video_file.filename)
        print("Saving file to:", filepath)
        video_file.save(filepath)

        return f"File uploaded: {video_file.filename}"

    return "No input provided"

if __name__ == "__main__":
    app.run(debug=False)