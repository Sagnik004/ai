from pathlib import Path
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.load import loads
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

load_dotenv()

# Initialize model setup
model = ChatOpenAI(model="gpt-5.6-luna", temperature=0.5)

# Setup UI for taking user input
st.header("Research Tool")

paper_input = st.selectbox(
    "Select Research Paper Name:",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

style_input = st.selectbox(
    "Select Explanation Style:",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)

length_input = st.selectbox(
    "Select Explanation Length:",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

# Read from the file and deserialize into a PromptTemplate
saved_template_json_string = Path("1_template.json").read_text(encoding="utf-8")
template = loads(
    saved_template_json_string, allowed_objects=[PromptTemplate, ChatPromptTemplate]
)

# Fill the placeholders in prompt template with user provided details
prompt = template.invoke(
    {
        "paper_input": paper_input,
        "style_input": style_input,
        "length_input": length_input,
    }
)

# Send it to LLM on button click and display result content
if st.button("Summarize"):
    response = model.invoke(prompt)
    st.write(response.content)
