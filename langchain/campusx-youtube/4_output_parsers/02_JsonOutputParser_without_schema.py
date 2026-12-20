from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

parser = JsonOutputParser()

template = PromptTemplate(
    template="Give me the name, age, and city of a fictional person.\n{format_instruction}",
    input_variables=[],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)

# prompt = template.format()
# response = model.invoke(prompt)
# final_result = parser.parse(response.content)

chain = template | model | parser
final_result = chain.invoke({})

print(final_result)
print(type(final_result)) # <class 'dict'>
