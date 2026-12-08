from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

# Create chat template (MessagesPlaceholder is to inject the previous conversation before sending the latest user query)
chat_template = ChatPromptTemplate(
    [
        ("system", "You are a helpful customer support agent"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{query}"),
    ]
)

# Load chat history
chat_history = []
with open("4_chat_history.txt") as f:
    chat_history.extend(f.readlines())

# ['HumanMessage(content="I want to request a refund for my order #12345.")\n', 'AIMessage(content="Your refund request for order #12345 has been initiated. It will be processed in next 3-5 business days.")']
# print(chat_history)

# Create the prompt
prompt = chat_template.invoke(
    {"chat_history": chat_history, "query": "Where is my refund?"}
)

# print(prompt)
"""
messages=[SystemMessage(content='You are a helpful customer support agent', additional_kwargs={}, response_metadata={}, 
id='lc_99999999-9999-9999-999x-xxxxxx999999'), HumanMessage(content='HumanMessage(content="I want to request a refund 
for my order #12345.")\n', additional_kwargs={}, response_metadata={}), HumanMessage(content=
'AIMessage(content="Your refund request for order #12345 has been initiated. It will be processed in next 3-5 
business days.")', additional_kwargs={}, response_metadata={}), HumanMessage(content='Where is my refund?', 
additional_kwargs={}, response_metadata={}, id='lc_99999999-9999-9999-999x-xxxxxx999999')]
"""

response = model.invoke(prompt)
print(response.content)
"""
Your refund for order **#12345** was initiated and is expected to be processed within **3–5 business days**. 
After processing, your bank or payment provider may take additional time to post the credit.
If it has been more than 5 business days since the refund was initiated, please contact us with the payment 
method used so we can investigate its status.
"""
