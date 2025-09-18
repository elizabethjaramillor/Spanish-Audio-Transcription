# ---- Spanish Audio Transcription with Whisper ----
# Python Code for Spanish transcripts 


import os
import whisper

#Change: Full path to your audio file: file name: name.m4a
audio_path = r"/Users/.../Downloads/name.m4a"

# Load Whisper model
# Options: "tiny", "base", "small", "medium", "large-v3"
model = whisper.load_model("medium")

print("Transcribing, please wait...")

# Transcribe in Spanish
result = model.transcribe(
    audio_path,
    language="es",      
    task="transcribe",  
    verbose=False
)

# Save plain transcript
base = os.path.splitext(audio_path)[0]
txt_path = base + "_transcript.txt"
with open(txt_path, "w", encoding="utf-8") as f:
    f.write(result["text"].strip())

# Save with timestamps (SRT format)
srt_path = base + "_transcript.srt"
with open(srt_path, "w", encoding="utf-8") as f:
    for i, segment in enumerate(result["segments"], start=1):
        start = segment["start"]
        end = segment["end"]
        text = segment["text"].strip()

        # Format hh:mm:ss,ms
        def format_time(t):
            h = int(t // 3600)
            m = int((t % 3600) // 60)
            s = int(t % 60)
            ms = int((t * 1000) % 1000)
            return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

        f.write(f"{i}\n{format_time(start)} --> {format_time(end)}\n{text}\n\n")

print("Done!")
print("Transcript saved to:", txt_path)
print("Subtitles saved to:", srt_path)
