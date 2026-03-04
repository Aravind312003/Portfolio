import streamlit as st
import os

st.set_page_config(
    page_title="Aravind Deepak K",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Read the HTML file
with open("portfolio.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Hide all Streamlit UI and make iframe fill the entire viewport
st.markdown("""
<style>
#MainMenu, footer, header { visibility: hidden; }
section[data-testid="stSidebar"] { display: none !important; }
.block-container, [data-testid="stAppViewBlockContainer"] {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}
[data-testid="stAppViewContainer"], .stApp {
    background: #080b14 !important;
    padding: 0 !important;
    margin: 0 !important;
}
/* Make the iframe fill full screen */
iframe {
    position: fixed !important;
    top: 0 !important;
    left: 0 !important;
    width: 100vw !important;
    height: 100vh !important;
    border: none !important;
    z-index: 9999 !important;
}
</style>
""", unsafe_allow_html=True)

import streamlit.components.v1 as components
components.html(html_content, height=800, scrolling=True)