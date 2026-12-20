from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

# 1st prompt → detailed report
template1 = PromptTemplate(
    template="Write a detailed report on {topic}", input_variables=["topic"]
)

# 2nd prompt → 5 line summary
template2 = PromptTemplate(
    template="Write a 5 line summary on the following text. \n{text}",
    input_variables=["text"],
)

# Create the parser
parser = StrOutputParser()

# Create a chain and invoke with user input
chain = template1 | model | parser | template2 | model | parser

response = chain.invoke({"topic": "black hole"})

print(response)
