
import os
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv(override=True)

# Disable LangSmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["LANGSMITH_TRACING"] = "false"

# Streamlit page configuration
st.set_page_config(
    page_title="AI Translator",
    page_icon="🌐",
    layout="centered"
)

# Application title
st.title("🌐 AI Language Translator")
st.write("Translate your text into different languages using AI.")

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Create prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a professional language translator. "
        "Translate the given text into {language}. "
        "Preserve the original meaning."
    ),
    ("human", "{text}")
])

# Initialize parser
parser = StrOutputParser()

# Create chain
chain = prompt | llm | parser

# User input
text = st.text_area(
    "Enter text to translate:",
    placeholder="Enter your text here..."
)

# Target language
language = st.selectbox(
    "Select target language:",
    [
        "Telugu",
        "English",
        "Hindi",
        "Tamil",
        "Kannada",
        "Malayalam",
        "French",
        "German",
        "Spanish",
        "Japanese"
    ]
)

# Translate button
if st.button("Translate", type="primary"):

    if text.strip():

        try:
            with st.spinner("Translating..."):

                result = chain.invoke({
                    "text": text,
                    "language": language
                })

            st.success("Translation completed!")

            st.subheader("Translated Text")

            st.write(result)

        except Exception as e:
            st.error(f"Translation failed: {e}")

    else:
        st.warning("Please enter some text.")

