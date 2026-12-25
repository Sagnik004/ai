"""
                                         ┌───────────────────────────┐
                                     ┌──>│    RunnablePassthrough    │
                                     │   │    (to print the joke)    │
         ┌───────────────────────────┐   └───────────────────────────┘
Topic ──>│ prompt_1 -> LLM -> parser ├──┤
         │    (joke generator)       │   ┌───────────────────────────┐
         └───────────────────────────┘   │ prompt_2 -> LLM -> parser │
                                     └──>│     (explain joke)        │
                                         └───────────────────────────┘
"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough,
)

load_dotenv()

model_openai = ChatOpenAI(model="gpt-5.6-luna")

parser = StrOutputParser()

joke_generate_prompt = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

explain_joke_prompt = PromptTemplate(
    template="Explain the following joke: {joke}", input_variables=["joke"]
)

joke_generator_chain = RunnableSequence(joke_generate_prompt, model_openai, parser)

joke_explanation_chain = RunnableSequence(explain_joke_prompt, model_openai, parser)

parallel_chain = RunnableParallel(
    {
        "joke": RunnablePassthrough(),
        "explanation": joke_explanation_chain,
    }
)

final_chain = RunnableSequence(joke_generator_chain, parallel_chain)

response = final_chain.invoke({"topic": "Christmas"})
print(response)
"""
{
    'joke': 'Why did Santa go to music school?\n\nBecause he wanted to improve his wrap skills. 🎁',
    'explanation': 'It’s a pun on **“wrap”** and **“rap.”**\n\n- Santa **wraps** presents.\n- A music school can help him improve his **rap** skills.\n\nSo Santa went to music school to get better at “wrapping”—meaning both gift-wrapping and rapping songs. 🎁🎤',
}
"""
