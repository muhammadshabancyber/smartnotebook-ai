"""App-wide settings."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
DB_PATH = DATA_DIR / "smartnotebook.db"

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

CHUNK_SIZE = 1200
CHUNK_OVERLAP = 150
TOP_K = 5
MAX_CONTEXT_CHARS = 30000
SUPPORTED_TYPES = ["pdf", "docx", "txt", "md"]


def get_api_key():
    """Look for the key in the UI, env vars, then Streamlit secrets."""
    try:
        import streamlit as st

        key = st.session_state.get("api_key")
        if key:
            return key
    except Exception:
        pass

    key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if key:
        return key

    try:
        import streamlit as st

        return st.secrets.get("GEMINI_API_KEY")
    except Exception:
        return None
