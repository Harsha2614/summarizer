import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def summarize_transcript(transcript: str) -> str:
    """
    Generates a concise meeting summary using GPT-4o-mini.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "[SUMMARY-FAILED] OPENAI_API_KEY not set."

    if len(transcript.strip()) < 50:
        return "Transcript too short for summarization."

    try:
        print("⚡ Generating summary quickly (no chunking)...")
        client = OpenAI(api_key=api_key)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an efficient and precise meeting summarizer."},
                {"role": "user", "content": f"Summarize this meeting:\n\n{transcript}"}
            ],
            max_tokens=400,
            temperature=0.4,
        )

        summary = response.choices[0].message.content.strip()
        print("✅ Summary generated successfully.")
        return summary

    except Exception as e:
        print("❌ Summarization failed:", e)
        return f"[SUMMARY-ERROR] {str(e)}"
