from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from user_review_01 import user_review

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")


# Schema (using json_schema)
json_schema = {
    "title": "Review",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "All the key themes discussed in the review in a list",
        },
        "summary": {"type": "string", "description": "A brief summary of the review"},
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"],
            "description": "Sentiment of the review, either positive or negative",
        },
        "pros": {
            "type": ["array", "null"],
            "items": {"type": "string"},
            "description": "All the pros inside a list",
        },
        "cons": {
            "type": ["array", "null"],
            "items": {"type": "string"},
            "description": "All the cons inside a list",
        },
        "name": {"type": ["string", "null"], "description": "The name of the reviewer"},
    },
    "required": ["key_themes", "summary", "sentiment"],
}


# Wrap model to return structured output
structured_model = model.with_structured_output(json_schema)

# Invoke model using the structured model wrapper
response = structured_model.invoke(user_review)

# print(response)
print(f"Key themes: {response["key_themes"]}\n")
print(f"Summary: {response["summary"]}\n")
print(f"Sentiment: {response["sentiment"]}\n")
print(f"Pros: {response["pros"]}\n")
print(f"Cons: {response["cons"]}\n")
print(f"Name: {response["name"]}\n")
