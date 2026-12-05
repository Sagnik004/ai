# Component-1 of LangChain - Models

## Project Setup

Create new venv (alternatively initialize as an `uv` managed project) & activate it:

```shell
python -m venv .venv
.\.venv\Scripts\activate.bat # Windows specific command
```

Now create [requirements.txt](./requirements.txt) with the required dependencies.

Install dependencies with `pip install -r requirements.txt` command.

Create `.env` file and add the required secrets like `OPENAI_API_KEY` etc.

## Model Types

```mermaid
flowchart TD
  A[Language Models] --> B[LLMs]
  A[Language Models] --> C[Chat Models]
```

- **LLMs**: general purpose models used for raw text generation. They take a string (plain text) as input and returns a string (plain text). **These are legacy models and many providers stopped support for these models as of 2026**.
- **Chat Models**: language models specialized for conversational tasks. They take a sequence of messages as input and return chat messages as output. **Use these instead of legacy LLMs**.

## Temperature

`temperature` is a parameter that **controls the randomness of a language model's output**. It affects how **creative or deterministic** the responses are.

- **Lower values** (`0.0 - 0.3`) -> More **deterministic** and predictable.
- **Higher values** (`0.7 - 1.5`) -> More **random**, creative, and diverse.

| Use Case                                     | Recommended Temperature |
| -------------------------------------------- | ----------------------- |
| Factual answers (math, code, facts)          | `0.0 - 0.3`             |
| Balanced response (general QA, explanations) | `0.5 - 0.7`             |
| Creative writing, storytelling, jokes        | `0.9 - 1.2`             |
| Max randomness (wild ideas, brainstorming)   | `1.5+`                  |
