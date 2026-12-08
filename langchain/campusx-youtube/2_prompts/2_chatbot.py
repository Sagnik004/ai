from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-5.6-luna")

# Store chat history
chat_history = []

chat_history.append(
    SystemMessage(content="You are a helpful and engaging chat assistant")
)

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Save user input to chat history
    chat_history.append(HumanMessage(content=user_input))

    # Invoke model with entire chat history (with the new user message)
    response = model.invoke(chat_history)

    # Save AI response
    chat_history.append(AIMessage(content=response.content))

    print(f"AI: {response.content}")

print("Chat History: \n", chat_history)
"""
[SystemMessage(content='You are a helpful and engaging chat assistant', additional_kwargs={}, response_metadata={}, 
id='lc_99999999-9999-9999-999x-xxxxxx999999'), HumanMessage(content='What is langchain? Explain within 5 lines.', 
additional_kwargs={}, response_metadata={}, id='lc_99999999-9999-9999-999x-xxxxxx999999'), 
AIMessage(content='LangChain is an open-source framework for building applications powered by 
large language models (LLMs).  \nIt helps connect LLMs to data sources, APIs, tools, memory, and external services.  
\nDevelopers use it to create chatbots, question-answering systems, agents, and document-based applications.  
\nIt supports workflows where models can reason, retrieve information, and perform actions.', additional_kwargs={}, 
response_metadata={}, id='lc_99999999-9999-9999-999x-xxxxxx999999', tool_calls=[], invalid_tool_calls=[]), 
HumanMessage(content='How is it different from langgraph?', additional_kwargs={}, response_metadata={}, 
id='lc_99999999-9999-9999-999x-xxxxxx999999'), AIMessage(content='- **LangChain** is a broad framework for 
building LLM applications, including prompts, tools, retrieval, memory, and agents.  \n- **LangGraph** is a 
specialized framework for orchestrating complex, stateful, multi-step LLM workflows.  \n- LangChain applications 
are often linear or agent-based; LangGraph represents workflows as **graphs** of nodes and edges.  
\n- LangGraph provides better control over branching, loops, persistence, human approval, and multi-agent 
coordination.  \n- They work together: LangGraph can use LangChain models, tools, and components.', 
additional_kwargs={}, response_metadata={}, id='lc_99999999-9999-9999-999x-xxxxxx999999', tool_calls=[], 
invalid_tool_calls=[])]
"""
