from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

from user_input_01 import user_input

load_dotenv()

"""
Objective:
1. User will provide a long text (for example: a long detailed document on linear regression in the field of machine learning).
2. We will generate 2 things out of this long text:
  2.1 Notes
  2.2 Quiz
3. Combine both and display to user.
"""

# 1. Setup 3 models for 3 tasks (only 1 or 2 also can be used)
model_openai = ChatOpenAI(model="gpt-5.6-luna")
model_claude = ChatAnthropic(
    model_name="claude-haiku-4-5-20251001", timeout=None, stop=None
)
model_gemini = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")

# 2. Design the prompts
prompt1 = PromptTemplate(
    template="Generate short and simple notes from the following text:\n{text}",
    input_variables=["text"],
)

prompt2 = PromptTemplate(
    template="Generate 5 short question answers from the following text:\n{text}",
    input_variables=["text"],
)

prompt3 = PromptTemplate(
    template="Merge the provided notes and quiz into a single document.\nNotes: {notes}\nQuiz: {quiz}",
    input_variables=["notes", "quiz"],
)

# 3. Setup parser
parser = StrOutputParser()

# 4. Create the chains
parallel_chain = RunnableParallel(
    {
        "notes": prompt1 | model_openai | parser,
        "quiz": prompt2 | model_claude | parser,
    }
)

merge_chain = prompt3 | model_gemini | parser

chain = parallel_chain | merge_chain

# 5. Invoke chain, and get final result
final_result = chain.invoke({"text": user_input})
print(final_result)
