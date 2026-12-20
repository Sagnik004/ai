from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

"""
Objective: topic → LLM → detailed report → LLM → summary of key points
"""

# 1. Setup model, prompt, parser, and chain
model = ChatOpenAI(model="gpt-5.6-luna")

prompt1 = PromptTemplate(
    template="Generate a detailed report on {topic}", input_variables=["topic"]
)

prompt2 = PromptTemplate(
    template="Generate a 5 pointer summary with the key points from the following text.\n{text}",
    input_variables=["text"],
)

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

# 2. Invoke chain, and get final result
final_result = chain.invoke({"topic": "Unemployment in India in 2026"})
print(final_result)
