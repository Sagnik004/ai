# Structured Output

> [!NOTE]
> Even though Output Parsers can work with both type of models that does and does not support structured output natively, but they are primarily used now for models that does **not** support structured output natively (not trained to give structured output). If the model supports structured output natively, then make use of [`structured_output`](../3_structured_output/README.md).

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

- [CampusX](https://youtu.be/Op6PbJZ5b2Q?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- [LangChain reference docs](https://reference.langchain.com/python/langchain-core/output_parsers)

## What is "Output Parsers"?

- Output Parsers in LangChain help **convert raw LLM responses into structured formats like JSON, CSV, Pydantic models, and more**.
- They ensure **consistency**, **validation**, and **ease of use** in application.

## Types of Output Parsers

Though there are many different output parsers available, we will focus here only on the below ones which are mostly used -

1. **`StrOutputParser`**: extracts text content from a language model response and returns as a plain string.
2. **`JsonOutputParser`** converts text responses from a language model response into structured JSON / Python dictionary data.
3. **`PydanticOutputParser`**: turns unstructured text from a LLM into a validated, strongly-typed Python object defined by a Pydantic `BaseModel`.
4. **`StructuredOutputParser`**: text response into a structured dictionary. It's biggest advantage is that we can enforce schema through it. _However, it is moved to legacy now, use either `.with_structured_output()` or `PydanticOutputParser` or `JsonOutputParser`. Here `ResponseSchema` was used to enforce schema, we can achieve the same by passing Pydantic model to `JsonOutputParser`, see [02_JsonOutputParser_with_schema.py](./02_JsonOutputParser_with_schema.py)._

## StrOutputParser

- Simplest output parser in LangChain.
- Parse LLM output and return as plain string.
- Like LLM might return a lot of extra information along with actual content (`response.content`), `StrOutputParser` extracts that content and give it.

_If we can just do `response.content`, why to use `StrOutputParser`?_

The benefit of parsers like `StrOutputParser` really shows up when we have a use case like topic → LLM → Detailed Report → LLM → 5 Lines Summary, linking it with a parser makes the code very easy and compatible with chains like `PromptTemplate1 | model | parser | PromptTemplate2 | model | parser`.

## JsonOutputParser

- Parse the output of an LLM call to a JSON object.
- Earlier we could not enforce a schema using `JsonOutputParser`, and we had to make use of `ResponseSchema` feature in `StructuredOutputParser` to do so. But, now we can pass a Pydantic model to `JsonOutputParser` to enforce a schema.

_Limitations_

- Though we can enforce a schema using `JsonOutputParser`, they are still just "schema hints".
- `JsonOutputParser` uses our Pydantic model to generate the JSON schema instructions for the prompt.
- Hence, these are not strict runtime validations on the returned data.
- If the LLM returns year: "2010" (a string) instead of an integer, or omits a field, `JsonOutputParser` will still return the dictionary without raising a validation error.
- To get strict validation and a Pydantic object back as response, make use of [`PydanticOutputParser`](#pydanticoutputparser).

## PydanticOutputParser

- It is a **structured output parser** in LangChain that uses **Pydantic models** to **enforce schema validation** while processing LLm responses.
- Why use it?
  - **Strict Schema Enforcement**: ensures that LLM responses follow a well defined structure.
  - **Type Safety**: automatically converts LLM outputs into Python objects.
  - **Easy Validation**: uses Pydantic's built-in validation to catch incorrect or missing data.
  - **Seamless Integration**: works well with other LangChain components.
