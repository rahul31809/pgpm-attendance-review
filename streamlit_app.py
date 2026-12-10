"""PGPM Attendance Review (Group 6) - Streamlit wrapper.

Embeds the self-contained, synthetic-data prototype (pgpm_attendance_demo.html)
unchanged. All logic runs in the browser; no data is sent to the Streamlit server.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="PGPM Attendance Review · Group 6",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Remove Streamlit's own padding/header so the prototype uses the full window.
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer, #MainMenu {display: none;}
      .block-container {padding: 0.5rem 0.75rem 0 0.75rem; max-width: 100%;}
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "pgpm_attendance_demo.html"
html = html_path.read_text(encoding="utf-8")

components.html(html, height=1000, scrolling=True)
