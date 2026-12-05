from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
  # repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
  task="task-generation",
  model="ibm-granite/granite-4.2-30b"
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("What is the capital of India?")
print(response.content)
