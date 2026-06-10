import os
from groq import Groq
from dotenv import load_dotenv
from .base import Transcriber

load_dotenv()

class GroqTranscriber(Transcriber):
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")
        self.client = Groq(api_key=api_key)

    def transcribe(self, wav_path: str) -> str:
        with open(wav_path, "rb") as f:
            result = self.client.audio.transcriptions.create(
                model="whisper-large-v3",
                file=("audio.wav", f),
                response_format="text"
            )
        return result.strip()

