from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")


# 1. Define schema (replaces ResponseSchema from StructuredOutputParser)
class FactsResponse(BaseModel):
    fact_1: str = Field(description="This is fact 1")
    fact_2: str = Field(description="This is fact 2")
    fact_3: str = Field(description="This is fact 3")


# 2. Initialize the parser with the schema
parser = JsonOutputParser(pydantic_object=FactsResponse)

# 3. Inject format_instructions into our prompt
template = PromptTemplate(
    template="Give me 3 facts about {topic}.\n{format_instruction}",
    input_variables=["topic"],
    partial_variables={"format_instruction": parser.get_format_instructions()},
)

# 4. Build and invoke the chain
chain = template | model | parser

final_result = chain.invoke({"topic": "Northern lights"})

print(final_result)
# {'fact_1': 'The Northern Lights, also called the aurora borealis, occur when charged particles from the Sun interact with gases in Earth’s atmosphere.', 'fact_2': 'They are most commonly seen near the Arctic Circle, in places such as Norway, Sweden, Finland, Iceland, Canada, and Alaska.', 'fact_3': 'Their colors depend on the atmospheric gas involved: oxygen often produces green or red light, while nitrogen can create blue or purple hues.'}
