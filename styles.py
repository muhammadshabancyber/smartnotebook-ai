"""Small CSS tweaks."""
import streamlit as st

CSS = """
<style>
.block-container {padding-top: 2rem; padding-bottom: 1rem;}
div[data-testid="stChatMessage"] {border-radius: 12px;}
</style>
"""


def inject_styles():
    st.markdown(CSS, unsafe_allow_html=True)
