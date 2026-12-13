from typing_extensions import TypedDict, Annotated, Optional, Literal

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from user_review_01 import user_review

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")


# Schema (using TypedDict)
class ReviewDict(TypedDict):
    """Details of a user review."""

    key_themes: Annotated[
        list[str], "Capture all the key themes discussed in the review in a list"
    ]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[
        Literal["pos", "neg"],
        "Return sentiment of the review, either positive or negative",
    ]  # Enforce response format to only "pos" or "neg"
    pros: Annotated[Optional[list[str]], "Capture all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Capture all the cons inside a list"]


# Wrap model to return structured output
structured_model = model.with_structured_output(ReviewDict)

# Invoke model using the structured model wrapper
response = structured_model.invoke(user_review)
print(
    response
)  # No need of `response.content` because output structure is already mentioned
# print(response["summary"])
# print(f"Sentiment: {response["sentiment"]}")
