"""
                                            ┌───────────────────────────┐
                                        ┌──>│    RunnablePassthrough    │
                                        │   │    (to print the joke)    │
┌────────┐    ┌─────┐    ┌────────┐     │   └───────────────────────────┘
│ Prompt │───>│ LLM │───>│ Parser ├─────┤
└────────┘    └─────┘    └────────┘     │   ┌───────────────────────────┐
                                        └──>│      RunnableLambda       │
                                            │   (to print words count)  │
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
    RunnableLambda,
)

load_dotenv()


def word_counter(text: str):
    """Returns the count of words in the text"""
    return len(text.split())


model_openai = ChatOpenAI(model="gpt-5.6-luna")

parser = StrOutputParser()

joke_generate_prompt = PromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

explain_joke_prompt = PromptTemplate(
    template="Explain the following joke: {joke}", input_variables=["joke"]
)

joke_generator_chain = RunnableSequence(joke_generate_prompt, model_openai, parser)

parallel_chain = RunnableParallel(
    {
        "joke": RunnablePassthrough(),
        "word_count": RunnableLambda(word_counter),
    }
)

final_chain = RunnableSequence(joke_generator_chain, parallel_chain)

response = final_chain.invoke({"topic": "AI"})
"""
{
    'joke': 'I asked an AI to tell me a joke about artificial intelligence.\n\nIt said, “Sure—but first, please verify you’re not a robot.”',
    'word_count': 22,
}
"""

print(
    f"Response: {response}\n\nJoke: {response["joke"]}\n\nWord Count: {response["word_count"]}"
)
"""
Response: {'joke': 'Why did the AI go to therapy?\n\nBecause it had too many unresolved issues in its cache.', 'word_count': 17}

Joke: Why did the AI go to therapy?

Because it had too many unresolved issues in its cache.

Word Count: 17
"""
