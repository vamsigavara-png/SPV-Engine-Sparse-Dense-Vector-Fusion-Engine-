from pathlib import Path
import json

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

def get_secret_section(name: str) -> dict:
    try:
        value = st.secrets.get(name, {})
        return dict(value) if value else {}
    except Exception:
        return {}


firebase_config = get_secret_section("firebase")
if not firebase_config:
    try:
        raw_firebase = st.secrets.get("FIREBASE_CONFIG", "")
        firebase_config = json.loads(raw_firebase) if raw_firebase else {}
    except Exception:
        firebase_config = {}

emailjs = get_secret_section("emailjs")
email_config = {
    "serviceId": emailjs.get("service_id", emailjs.get("serviceId", "")),
    "templateId": emailjs.get("template_id", emailjs.get("templateId", "")),
    "publicKey": emailjs.get("public_key", emailjs.get("publicKey", "")),
    "webhookUrl": emailjs.get("webhook_url", emailjs.get("webhookUrl", "")),
}

bootstrap = (
    "<script>window.__firebase_config = "
    + json.dumps(firebase_config).replace("<", "\\u003c")
    + "; window.__spv_email_config = "
    + json.dumps(email_config).replace("<", "\\u003c")
    + ";</script>"
)
html = html_path.read_text(encoding="utf-8")
html = html.replace('<script type="module">', bootstrap + "\n<script type=\"module\">", 1)

components.html(
    html,
    height=1050,
    scrolling=True,
)
