# Chains

## Project Setup

Create new venv (alternatively initialize as an `uv` managed project) & activate it:

```shell
python -m venv .venv
.\.venv\Scripts\activate.bat # Windows specific command
```

Now create [requirements.txt](./requirements.txt) with the required dependencies.

Install dependencies with `pip install -r requirements.txt` command.

Create `.env` file and add the required secrets like `OPENAI_API_KEY` etc.

## Resources

- [CampusX](https://www.youtube.com/watch?v=5hjrPILA3-8&list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0&index=9)
- LangChain reference docs:
  - [RunnableParallel](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableParallel)

## What & Why "Chains"?

- Applications built to interact with LLMs usually consist of a sequence of smaller steps.
- For example, a simple application takes user input, creates a prompt, adds the user input to it, sends it to the LLM, receives and processes the response, and finally returns the result to the user.
- These smaller steps work together to form the complete application.
- Handling each step manually can make the code complex. This may not be obvious in smaller applications, but as the application grows, the code complexity increases.
- This is where **Chains** come into the picture.
- Chains allow us to connect these smaller steps into a pipeline to build the application.
- The output of one step is automatically passed as the input to the next step.
- We provide the input to the first step (if required, such as user input) and invoke the chain. The first step executes automatically, passes its output to the second step, and triggers it automatically. This process continues until all steps in the chain are completed.
- This is the basic benefit of Chains, known as **Linear or Sequential Chains**. Other types of chains are also available, such as **Parallel Chains** and **Conditional Chains**.
