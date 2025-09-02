import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

TTS_RATE = int(os.getenv("TTS_RATE", 185))
TTS_VOICE = os.getenv("TTS_VOICE", "")

CHROMA_COLLECTION = os.getenv("CHROMA_COLLECTION", "book_summaries")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
