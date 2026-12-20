from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

# 1. Define schema
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(gt=18, description="Age of the person")
    city: str = Field(description="City where the person lives")

# 2. Initialize the parser with the schema
parser = PydanticOutputParser(pydantic_object=Person)

# 3. Inject format_instructions into our prompt
template = PromptTemplate(
    template="Generate the name, age, and city of a fictional {place} person.\n{format_instruction}",
    input_variables=["place"],
    partial_variables={"format_instruction": parser.get_format_instructions()}
)

# 4. Build and invoke the chain
chain = template | model | parser

final_result = chain.invoke({"place": "Indian"})

print(final_result) # name='Ananya Kulkarni' age=29 city='Pune' → Pydantic object

# prompt = template.invoke({"place": "British"})
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)
# print(final_result) # name='Eleanor Whitmore' age=34 city='Bath'
# print(type(final_result)) # <class '__main__.Person'> → Pydantic object
# print(final_result.name) # Eleanor Whitmore
