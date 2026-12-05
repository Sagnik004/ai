from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)

documents = [
    "Virat Kohli is an India cricketer known for aggresive batting and leadership.",
    "MS Dhoni is a former India cricket captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an India fast bowler known for unorthodox bowling action and yorker's.",
]

user_query = "tell me about tendulkar"

doc_embeddings = embedding.embed_documents(documents)
user_query_embedding = embedding.embed_query(user_query)
# print(doc_embeddings)
# print(user_query_embedding)

# [[0.63931661 0.35207618 0.34345795 0.39633855 0.38196776]]
scores = cosine_similarity([user_query_embedding], doc_embeddings)[0] # type: ignore[arg-type]
# print(scores) # [0.63935083 0.35216347 0.34345795 0.39633855 0.38279265]

# Sort the scores and pick the highest matching value.
# But before that associate the current index with the score value to be able to identify its original position before sorting.
index, score = sorted(list(enumerate(scores)), key=lambda x:x[1])[-1]

print(f"User: {user_query}")
print(f"Assistant: {documents[index]}")
print(f"Similarity score is: {score}")
