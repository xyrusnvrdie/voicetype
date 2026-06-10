#!/usr/bin/env python3
"""
VoiceType - System-wide speech-to-text for Wayland
Press Super+F5 to start recording, press again to stop and paste.
"""

import os
import sys
import signal
import subprocess
import numpy as np
import sounddevice as sd
from scipy.io.wavfile import write
from pathlib import Path

# Add project root to path for imports
sys.path.insert(0, str(Path(__file__).parent))
from transcribe import get_transcriber

PID_FILE = "/tmp/voicetype.pid"
WAV_FILE = "/tmp/voicetype.wav"
SAMPLERATE = 16000
CHANNELS = 1


def notify(title, message):
    subprocess.run(["notify-send", title, message])


def start_recording():
    with open(PID_FILE, "w") as f:
        f.write(str(os.getpid()))

    notify("🔴 VoiceType", "Recording... press Super+F5 to stop")
    print("🔴 Recording...")

    audio_chunks = []
    stop_flag = {"stop": False}

    def handle_sigterm(signum, frame):
        stop_flag["stop"] = True

    signal.signal(signal.SIGTERM, handle_sigterm)

    def callback(indata, frames, time, status):
        if status:
            print(f"Status: {status}")
        audio_chunks.append(indata.copy())

    with sd.InputStream(samplerate=SAMPLERATE, channels=CHANNELS,
                        dtype="int16", callback=callback):
        while not stop_flag["stop"]:
            sd.sleep(100)

    if not audio_chunks:
        notify("❌ VoiceType", "No audio captured")
        cleanup()
        return

    # Save WAV
    audio_data = np.concatenate(audio_chunks, axis=0)
    write(WAV_FILE, SAMPLERATE, audio_data)
    print("✅ Audio saved, transcribing...")
    notify("🟡 VoiceType", "Transcribing...")

    # Transcribe
    try:
        transcriber = get_transcriber(backend="groq")
        text = transcriber.transcribe(WAV_FILE)
        print(f"📝 Transcript: {text}")
    except Exception as e:
        notify("❌ VoiceType", f"Transcription failed: {e}")
        print(f"❌ Error: {e}")
        cleanup()
        return

    # Paste via wtype
    subprocess.run(["wtype", "-"], input=text, text=True)
    notify("🟢 VoiceType", f"Pasted: {text[:60]}")
    print("🟢 Done!")

    # Cleanup WAV
    if os.path.exists(WAV_FILE):
        os.remove(WAV_FILE)

    cleanup()


def cleanup():
    if os.path.exists(PID_FILE):
        os.remove(PID_FILE)


def stop_recording():
    with open(PID_FILE, "r") as f:
        pid = int(f.read().strip())
    print(f"⏹ Stopping (PID {pid})")
    os.kill(pid, signal.SIGTERM)


def main():
    if os.path.exists(PID_FILE):
        stop_recording()
    else:
        start_recording()


if __name__ == "__main__":
    main()