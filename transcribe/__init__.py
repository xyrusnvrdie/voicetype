from .groq_backend import GroqTranscriber

def get_transcriber(backend="groq"):
    if backend == "groq":
        return GroqTranscriber()
    raise ValueError(f"Unknown backend: {backend}")

