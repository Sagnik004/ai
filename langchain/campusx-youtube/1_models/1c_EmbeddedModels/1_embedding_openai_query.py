from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=32,  # Higher the value of dimension, more the semantic context will be captured (more cost as well)
)

response = embedding.embed_query("New Delhi is the capital of India.")
print(str(response))  # 32 dimensional vector for the query provided
