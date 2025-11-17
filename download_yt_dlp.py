import subprocess
import sys
import os

# Install yt-dlp
subprocess.run([sys.executable, "-m", "pip", "install", "yt-dlp"])

# URL of the video
url = "https://youtu.be/1JNjS92l6Yg?si=Wr6upiCcRH32nq1z"

# Get the transcript
result = subprocess.run([
    sys.executable, "-m", "yt_dlp",
    "--write-auto-subs",
    "--sub-lang", "en",
    "--skip-download",
    "--output", "transcript",
    url
], capture_output=True, text=True)

if result.returncode == 0:
    print("Transcript downloaded successfully.")
    # Read the transcript file
    transcript_file = "transcript.en.vtt"  # Assuming VTT format
    if os.path.exists(transcript_file):
        with open(transcript_file, 'r') as f:
            transcript = f.read()
        print("Transcript content:")
        print(transcript)
    else:
        print("Transcript file not found.")
else:
    print("Error downloading transcript:")
    print(result.stderr)