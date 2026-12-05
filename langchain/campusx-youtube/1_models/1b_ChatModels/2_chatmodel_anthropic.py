from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model_name="claude-haiku-4-5-20251001", timeout=None, stop=None)

response = model.invoke("What is the capital of India?")
print(response.content) # The capital of India is **New Delhi**. It is located in the northern part of the country and serves as the seat of the Indian government.
