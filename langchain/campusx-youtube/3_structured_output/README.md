# Structured Output

## Project Setup

Create new venv (alternatively initialize as an `uv` managed project) & activate it:

```shell
python -m venv .venv
.\.venv\Scripts\activate.bat # Windows specific command
```

Now create [requirements.txt](./requirements.txt) with the required dependencies.

Install dependencies with `pip install -r requirements.txt` command.

Create `.env` file and add the required secrets like `OPENAI_API_KEY` etc.

## What is "Structured Output"?

In LangChain, structured output refers to the practice of having language models return responses in a well-defined data format (for example: JSON), rather than free form text. This makes the model output easier to parse and work with programmatically.

## Ways to get structured output

There are 2 types of LLM's we can see -

- LLM's who have the required training and can generate structured output by itself (example: GPT, Claude models).
- LLM's who can _not_ generate structured output by itself.

**In LangChain we can work with both these types of LLM's and generate structured output.**

- For models that support structured output: LangChain provides `with_structured_output` function to work with those.
- For models that does _not_ support structured output: LangChain provides `output_parsers`. OutputParsers classes in LangChain provide the feature to give structure to unstructured data when LLM does not support it by default.

> Structured output details are in this section (3), OutputParsers details are in next section (4).

## How to provide the data format (schema)?

In LangChain, there are 3 ways to provide the data format -

- TypedDict
- Pydantic
- JSON Schema

## TypedDict

It is a way to define a dictionary in Python where we specify what keys and values should exist in it. It helps to ensure that out dictionary follows a specific structure always.

_Why use TypedDict here?_

- It tells Python what keys are required and what type of values they should have.
- It does **not** validate data at runtime, it just help with type hints for better coding experience.

## Pydantic

It is a data validation and data parsing library for Python. It ensures that the data we work with is correct, structured, and type safe.

## JSON Schema

JSON schema is useful when we have multiple programming languages and they share this same schema (as JSON is an universal format it is supported in all major programming languages).

## When to use which one?

- Use `TypedDict` if we:
  - **Need only type hints** (basic structure enforcement).
  - **Don't need validation** (e.g. checking numbers are positive).
  - **Trust the LLM** to return correct data.
- Use `Pydantic` if we:
  - **Need data validation** (e.g. sentiment must be `"positive"`, `"negative"`, or `"neutral"`).
  - **Need default values** if the LLM misses fields.
  - **Need automatic type conversion** (e.g. "100" → 100).
- Use `JSON Schema` if we:
  - **Don't want to import extra Python libraries** (Pydantic).
  - **Need validation** but **don't need Python objects.**
  - Want to define structure **in a standard JSON format**.

| Feature                      | TypedDict ✅ | Pydantic 🚀 | JSON Schema 🌐 |
| ---------------------------- | ------------ | ----------- | -------------- |
| Basic structure              | ✅           | ✅          | ✅             |
| Type enforcement             | ✅           | ✅          | ✅             |
| Data validation              | ❌           | ✅          | ✅             |
| Default values               | ❌           | ✅          | ❌             |
| Automatic conversion         | ❌           | ✅          | ❌             |
| Cross-language compatibility | ❌           | ❌          | ✅             |
