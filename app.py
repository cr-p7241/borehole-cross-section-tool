"""Streamlit wrapper for the borehole cross-section tool.

Run:  streamlit run app.py
The tool UI lives in borehole_cross_section.html (same folder) and is
embedded as-is, so the look and behaviour match the published version.
"""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Borehole Cross-Section Builder", layout="wide")

html_path = Path(__file__).parent / "borehole_cross_section.html"
# Re-read on every rerun so edits to the HTML show up after a browser refresh
html = html_path.read_text(encoding="utf-8")

components.html(html, height=2400, scrolling=True)
