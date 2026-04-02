import ffmpeg
import os

def split_audio(audio_path, output_dir="outputs/chunks"):
    os.makedirs(output_dir, exist_ok=True)

    chunk_duration = 60   # seconds
    overlap = 10          # seconds
    step = chunk_duration - overlap

    # Get duration of audio
    probe = ffmpeg.probe(audio_path)
    duration = float(probe['format']['duration'])

    chunks = []
    start = 0
    i = 0

    while start < duration:
        output_file = os.path.join(output_dir, f"chunk_{i:03d}.mp3")

        (
            ffmpeg
            .input(audio_path, ss=start, t=chunk_duration)
            .output(output_file)
            .run(overwrite_output=True, quiet=True)
        )

        chunks.append(output_file)

        start += step
        i += 1

    return output_dir