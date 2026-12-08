# Component-2 of LangChain - Prompts

## Project Setup

Create new venv (alternatively initialize as an `uv` managed project) & activate it:

```shell
python -m venv .venv
.\.venv\Scripts\activate.bat # Windows specific command
```

Now create [requirements.txt](./requirements.txt) with the required dependencies.

Install dependencies with `pip install -r requirements.txt` command.

Create `.env` file and add the required secrets like `OPENAI_API_KEY` etc.

To run any [Streamlit](https://streamlit.io/) file, use the following command: `streamlit run <file_name>`.

## Prompt Template

A **PromptTemplate** in LangChain is a structed way to create prompts dynamically by inserting variables into a predefined template. 

Instead of hardcoding prompts, PromptTemplate allows us to define placeholders that can be filled in at runtime with different inputs. This makes it reusable, flexible, and easy to manage, especially when working with dynamic user inputs or automated workflows.

_Why use PromptTemplate over f strings?_

1. Default validation
2. Reusable
3. LangChain ecosystem

## Messages Types

![Messages Types](./images/messages_types.png)

