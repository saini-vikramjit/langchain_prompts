import os
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"

import warnings
warnings.filterwarnings("ignore")

from langchain_openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

import streamlit as st

st.title("LangChain Prompt UI")

# Create a text input field for the user to enter their prompt
user_input = st.text_input("Enter your prompt:")

# When the user submits the prompt, display the response
if st.button("Submit"):
    # TODO: Add your prompt processing logic here
    pass
