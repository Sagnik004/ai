"""
!!! Do NOT execute this code, it will not run successfully. Support for OpenAI 
general purpose LLMs have officially ended in late 2026, use Chat models instead.
"""

from dotenv import load_dotenv
from langchain_openai import OpenAI

load_dotenv()

llm = OpenAI(model="gpt-5.6-luna")

response = llm.invoke("What is the capital of India?")
print(response)
