import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def transcribe_file(file_path: str) -> str:
    """
    Transcribes an audio file using OpenAI Whisper model.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "[TRANSCRIPTION-FAILED] OPENAI_API_KEY not set."

    try:
        print(f"🎙️ Sending '{os.path.basename(file_path)}' to Whisper for transcription...")
        client = OpenAI(api_key=api_key)

        with open(file_path, "rb") as audio_file:
            result = client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )

        transcript = result.text.strip()
        print("✅ Transcription complete.")
        return transcript

    except Exception as e:
        print("❌ Transcription failed:", e)
        return f"[TRANSCRIPTION-ERROR] {str(e)}"
