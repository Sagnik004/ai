"""
chain_1 → generate a joke about a topic (input=topic, output=joke)
chain_2 → provide explanation of a joke (input=joke, output=explanation)
final_chain → chain_1 + chain_2
"""

from abc import ABC, abstractmethod
import random


class NakliRunnable(ABC):

    @abstractmethod
    def invoke(self, input_data) -> dict[str, str] | str:
        pass


class NakliLLM(NakliRunnable):

    def __init__(self):
        print("LLM created")

    def predict(self, prompt: str):
        """This is not removed immediately for backward compatibility for a while"""
        response_list = [
            "New Delhi is the capital of India",
            "IPL is a cricket league.",
            "AI standands for Artificial Intelligence",
        ]
        return {"response": random.choice(response_list)}

    def invoke(self, input_data):
        """Here is the common invoke method now taking over predict method"""
        response_list = [
            "New Delhi is the capital of India",
            "IPL is a cricket league.",
            "AI standands for Artificial Intelligence",
        ]
        return {"response": random.choice(response_list)}


class NakliPromptTemplate(NakliRunnable):

    def __init__(self, template: str, input_variables: list[str]):
        self.template: str = template
        self.input_variables: list[str] = input_variables

    def format(self, input_dict: dict[str, str]):
        """This is not removed immediately for backward compatibility for a while"""
        return self.template.format(**input_dict)

    def invoke(self, input_data: dict[str, str]):
        """Here is the common invoke method now taking over format method"""
        return self.template.format(**input_data)


class NakliStrOutputParser(NakliRunnable):

    def __init__(self):
        pass

    def invoke(self, input_data: dict[str, str]) -> str:
        return input_data["response"]


# This is the magical component through which we can chain any
# number of components those inherit from NakliRunnable
class RunnableConnector(NakliRunnable):

    def __init__(self, runnable_list: list[NakliRunnable]):
        self.runnable_list = runnable_list

    def invoke(self, input_data):
        for runnable in self.runnable_list:
            input_data = runnable.invoke(
                input_data=input_data
            )  # See how the result is set into input_data itself so that next call sends that as input

        return input_data


# Creating the templates
template1 = NakliPromptTemplate(
    template="Write a joke about {topic}", input_variables=["topic"]
)

template2 = NakliPromptTemplate(
    template="Explain the following joke: {response}", input_variables=["response"]
)

# Creating the LLM
llm = NakliLLM()

# Creating the parser
parser = NakliStrOutputParser()

# Creating the chains with the help of RunnableConnector
chain1 = RunnableConnector([template1, llm])
chain2 = RunnableConnector([template2, llm, parser])
final_chain = RunnableConnector([chain1, chain2])

# Invoke final_chain and get final output
final_output = final_chain.invoke({"topic": "AI"})
print(final_output)
