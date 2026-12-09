"""Middle column: chat with the selected sources."""
import streamlit as st

from core.gemini_client import GeminiError
from core.rag import answer


def render_chat():
    st.subheader("💬 Chat")
    box = st.container(height=480)
    for m in st.session_state.messages:
        with box.chat_message(m["role"]):
            st.markdown(m["content"])

    question = st.chat_input("Apne documents ke baare mein poochein...")
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with box.chat_message("user"):
        st.markdown(question)
    with box.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            try:
                text, used = answer(
                    question,
                    st.session_state.selected_sources,
                    st.session_state.messages[:-1],
                )
            except GeminiError as e:
                text, used = f"⚠️ {e}", []
        st.markdown(text)
        if used:
            names = sorted({c["source_name"] for c in used})
            st.caption("Sources: " + ", ".join(names))
    st.session_state.messages.append({"role": "assistant", "content": text})
