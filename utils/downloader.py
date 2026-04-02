import yt_dlp
import os

def download_youtube_video(url, output_path="uploads"):
    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
        'outtmpl': f'{output_path}/video.%(ext)s',  # FIXED NAME
        'format': 'best[ext=mp4]',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return os.path.join(output_path, "video.mp4")


def download_audio(url, output_path="outputs"):
    os.makedirs(output_path, exist_ok=True)

    ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': f'{output_path}/audio.%(ext)s',

    # 👇 REQUIRED for section download
    #'download_ranges': yt_dlp.utils.download_range_func(None, [(0, 120)]),

    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return os.path.join(output_path, "audio.mp3")