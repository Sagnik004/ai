"""
This is a fake simulation of LLM and PromptTemplate components of LangChain.
It shows why separate chains had to be created for each integration.
"""

import random


class NakliLLM:
    def __init__(self):
        print("LLM created")

    def predict(self, prompt: str):
        """Sending a dummy random response, faking an LLM call"""
        response_list = [
            "New Delhi is the capital of India",
            "IPL is a cricket league.",
            "AI standands for Artificial Intelligence",
        ]
        return {"response": random.choice(response_list)}


class NakliPromptTemplate:
    def __init__(self, template: str, input_variables: list[str]):
        self.template: str = template
        self.input_variables: list[str] = input_variables

    def format(self, input_dict: dict[str, str]):
        """Returning a simple formatted version of prompt after substitutions"""
        return self.template.format(**input_dict)


"""
Here LangChain team introduced chains which could integrate 2 or more components.
This is the tight coupling chain era. So, lets simulate that with a NakliLLMChain
which will join the NakliLLM & NakliPromptTemplate.
"""


class NakliLLMChain:
    def __init__(self, llm: NakliLLM, prompt_template: NakliPromptTemplate):
        self.llm = llm
        self.prompt_template = prompt_template

    def run(self, input_data: dict[str, str]):
        """Generates final prompt from template and inputs, and calls the LLM"""
        final_prompt = self.prompt_template.format(input_dict=input_data)
        result = self.llm.predict(final_prompt)
        return result["response"]


"""
Now, with the NakliLLMChain, NakliLLM & NakliPromptTemplate we will build an 
very simple LLM application which takes "length" & "topic" as input from user, 
generate a prompt, and send it to LLM.
"""

# Creating the template
template = NakliPromptTemplate(
    template="Write a {length} poem about {topic}", input_variables=["length", "topic"]
)

# Creating the LLM
llm = NakliLLM()

# Creating the chain and invoking it
chain = NakliLLMChain(llm=llm, prompt_template=template)
response = chain.run({"length": "short", "topic": "India"})
print(response)

"""
If we look into NakliLLMChain class run function, we will realize it is very difficult 
to extend it where it can handle scenarios of making multiple LLM calls in a chain.
And this is happening because the way to interact with NakliLLM is via predict function,
and the way to interact with NakliPromptTemplate is format function. There is no
standard function to interact with both.
"""
