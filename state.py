"""Session state defaults."""
import copy

import streamlit as st

DEFAULTS = {
    "messages": [],
    "selected_sources": [],
    "studio_output": None,
    "studio_title": "",
    "uploader_key": 0,
    "api_key": "",
}


def init_state():
    for k, v in DEFAULTS.items():
        if k not in st.session_state:
            st.session_state[k] = copy.deepcopy(v)
