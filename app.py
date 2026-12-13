from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SPV Engine (Sparse + Dense Vector Fusion Engine)",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

html_path = Path(__file__).with_name("index.html")
if not html_path.exists():
    st.error("The application interface file index.html is missing.")
    st.stop()

# Keep the full existing browser interface and interactions inside the Streamlit app.
components.html(
    html_path.read_text(encoding="utf-8"),
    height=1050,
    scrolling=True,
)
