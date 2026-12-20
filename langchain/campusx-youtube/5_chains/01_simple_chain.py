from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# 1. Setup model, prompt, parser, and chain
model = ChatOpenAI(model="gpt-5.6-luna")

prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}", input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | model | parser

# 2. Invoke chain, and get final result
final_result = chain.invoke({"topic": "cricket"})
print(final_result)

# Visualize the chain ("grandalf" package needs to be installed)
chain.get_graph().print_ascii()
