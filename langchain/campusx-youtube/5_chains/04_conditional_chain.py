from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

"""
Objective:
1. User provides feedback on a product.
2. Analyze the feedback sentiment (positive or negative).
3. If the sentiment is:
  - "Positive" → then provide an appropriate response to user for a positive feedback.
  - "Negative" → then provide an appropriate response to user for a negative feedback.

For future: once "agents" are into the picture, this sentiment analysis can be extended further. 
Like, if sentiment is postive, provide a feedback form to user and ask to provide 5 star ratings, 
and if the sentiment is negative, then send the feedback as email to customer success/support 
team to look into it.
"""

# 1. Setup model
model_openai = ChatOpenAI(model="gpt-5.6-luna")


# 2. Set the response schema so that output is always consistent
class Feedback(BaseModel):
    sentiment: Literal["positive", "negative"] = Field(
        description="User feedback as positive or negative"
    )


# 3. Setup parsers
str_parser = StrOutputParser()
pydantic_parser = PydanticOutputParser(pydantic_object=Feedback)


# 4. Design the prompts
classify_sentiment_prompt = PromptTemplate(
    template="Classify the sentiment of the following user feedback text into either positive or negative:\n{user_feedback}\n{format_instruction}",
    input_variables=["user_feedback"],
    partial_variables={"format_instruction": pydantic_parser.get_format_instructions()},
)

postive_feedback_response_prompt = PromptTemplate(
    template="Write an appropriate response to this positive feedback:\n{feedback}",
    input_variables=["feedback"],
)

negative_feedback_response_prompt = PromptTemplate(
    template="Write an appropriate response to this negative feedback:\n{feedback}",
    input_variables=["feedback"],
)


# 4. Create the chains
classifier_chain = classify_sentiment_prompt | model_openai | pydantic_parser

branch_chain = RunnableBranch(
    (
        lambda x: x.sentiment == "positive",
        postive_feedback_response_prompt | model_openai | str_parser,
    ),
    (
        lambda x: x.sentiment == "negative",
        negative_feedback_response_prompt | model_openai | str_parser,
    ),
    RunnableLambda(lambda x: "Could not find sentiment"),
)

chain = classifier_chain | branch_chain


# 5. Invoke chain and get final result
final_result = chain.invoke({"user_feedback": "This is a terrible smartphone."})

print(final_result)
