"""Sidebar: API key and settings."""
import streamlit as st

from core.config import GEMINI_MODEL, get_api_key


def render_sidebar():
    with st.sidebar:
        st.title("📓 SmartNotebook AI")
        st.caption("Apne documents se chat karein aur study material banayein.")
        st.text_input(
            "Gemini API Key",
            type="password",
            key="api_key",
            help="aistudio.google.com se free key milti hai.",
        )
        if get_api_key():
            st.success("API key set ✅")
        else:
            st.warning("API key chahiye.")
        st.caption(f"Model: `{GEMINI_MODEL}`")
        if st.button("🧹 Clear chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
