from typing_extensions import Optional, Literal

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

from user_review_01 import user_review

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")


# Schema (using Pydantic)
class ReviewDict(BaseModel):
    """Details of a user review."""

    key_themes: list[str] = Field(
        description="All the key themes discussed in the review in a list"
    )
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos", "neg"] = Field(
        description="Sentiment of the review, either positive or negative"
    )
    pros: Optional[list[str]] = Field(
        default=None, description="All the pros inside a list"
    )  # Must provide a value for optional
    cons: Optional[list[str]] = Field(
        default=None, description="All the cons inside a list"
    )  # Must provide a value for optional
    name: Optional[str] = Field(
        default=None, description="The name of the reviewer"
    )  # Must provide a value for optional


# Wrap model to return structured output
structured_model = model.with_structured_output(ReviewDict)

# Invoke model using the structured model wrapper
response = structured_model.invoke(user_review)

print(response)
# print(response["summary"])
# print(f"Sentiment: {response["sentiment"]}")
