"""Right column: study tools and saved notes."""
import streamlit as st

from core import notes
from core.gemini_client import GeminiError
from core.study_tools import TOOLS, generate_tool


def render_studio():
    st.subheader("🎓 Studio")
    cols = st.columns(2)
    for i, name in enumerate(TOOLS):
        if cols[i % 2].button(name, key=f"tool_{name}", use_container_width=True):
            with st.spinner(f"{name} ban raha hai..."):
                try:
                    st.session_state.studio_output = generate_tool(
                        name, st.session_state.selected_sources
                    )
                    st.session_state.studio_title = name
                except GeminiError as e:
                    st.error(str(e))

    out = st.session_state.studio_output
    if out:
        st.markdown(f"**{st.session_state.studio_title}**")
        with st.container(height=300):
            st.markdown(out)
        if st.button("💾 Save to notes", use_container_width=True):
            notes.save_note(st.session_state.studio_title, out)
            st.toast("Note save ho gaya")
            st.rerun()

    st.divider()
    st.markdown("**📝 Saved notes**")
    saved = notes.get_notes()
    if not saved:
        st.caption("Abhi koi note nahi.")
    for n in saved:
        with st.expander(f"{n['title']} · {str(n['created_at'])[:16]}"):
            st.markdown(n["content"])
            if st.button("Delete", key=f"note_{n['id']}"):
                notes.remove_note(n["id"])
                st.rerun()
