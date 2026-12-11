import io
import json
import os
import pandas as pd
import streamlit as st
from openai import OpenAI
from pptx import Presentation

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

MODEL_NAME = "openai/gpt-oss-20b"

st.set_page_config(
    page_title="Dhofar University Assessment Generator",
    page_icon="🎓",
    layout="wide",
)


def get_groq_api_key() -> str:
    env_key = os.getenv("GROQ_API_KEY", "").strip()
    if env_key:
        return env_key
    try:
        secret_key = str(st.secrets.get("GROQ_API_KEY", "")).strip()
        if secret_key:
            return secret_key
    except Exception:
        pass
    return st.sidebar.text_input(
        "Groq API Key",
        type="password",
        placeholder="gsk_...",
        help="Get a free API key at console.groq.com or add GROQ_API_KEY in Streamlit Secrets",
    ).strip()
