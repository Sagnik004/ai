from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

response = model.invoke("What is the capital of India?")
print(response.content)

"""
[
  {
    'type': 'text', 
    'text': 'The capital of India is **New Delhi**.', 
    'extras': {
      'signature': 'a_long_string'
    }
  }
]
"""