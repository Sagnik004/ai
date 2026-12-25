# Runnables

> [!NOTE]
> Runnables is the behind the scenes of "Chains". Look into [chains section](../5_chains/README.md) for chain related details.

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

- CampusX
  - [Video 1](https://youtu.be/u3b-W1NgYa4?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
  - [Video 2](https://youtu.be/47nc0n-e4_w?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- LangChain reference docs:
  - https://reference.langchain.com/python/langchain-core/runnables
  - https://reference.langchain.com/python/langchain-core/runnables/base

## Why Runnables?

Looking back at the history - LangChain created LLM component, Prompt component for developers to easily work with different LLM providers, prompt styles etc.

Eventually chains came so that different components can be plugged togther to create an LLM based application more easily.

Initially, LangChain team created numerous pre-built chains in the framework for the repeating tasks that they would notice, like the few shown below:

![LangChain Built-in Chains](./images/built-in-chains-legacy.png)

Eventually, the issue with so many pre-built chains started showing up - **Too Many Chains**. With that came the challenges of _big codebase_, _developer confusion on the correct chain for a specific use case (steep learning curve) etc._

_Why so many chains had to be created?_

- Because the components of LangChain like the LLM, Prompts, Parsers, Retrievers etc. were not standardized.
- They have been developed independently, and they behave differently, as in they have different methods for working.
- These components were not developed with the intent of integration chains.
- For example: LLM component and Prompt component were never developed to be integrated together. So, when chain was introduced, a custom code (adapter code) "LLMChain" had to be written to integrate them.
- This was the primary bottleneck here.

_Runnables in the picture_

- Eventually LangChain team realized they will have to rewrite these LLM, Prompt, Parsers, Retrievers etc. components to follow a standardized format.
- So that these components can seamlessly connect with each other without needing a custom adapter code for each integration.
- This was made possible with the help of **Runnables**.

## What is Runnable?

- Runnable can be considered as a unit of work.
- Every runnable present in LangChain has a specific purpose, it does a specific work for us.
- Characteristics of a runnable are:
  - We can provide it an input, it process that input, and gives back the output.
  - All runnables follow a common interface, i.e. same set of methods example: `invoke()`, `batch()`, `stream()` etc.
  - We can connect them together and make them execute any complex workflows. The biggest benefit of connecting them together is that: output of one runnable is input to next one.
  - **The workflow we create by connecting runnables together, that itself is also a runnable. Which means we can connect this workflow with other runnables or other workflows. This makes it highly extensible.**

The best visual analogy of Runnables is lego blocks:

![Lego blocks](./images/logo_blocks.png)

## Examples

To see fake simulated examples of how pre-runnables and post-runnables things work, look into the below examples:

- [Before Runnables Era](./01_before_runnables_era.py)
- [After Runnables Now](./02_after_runnables_now.py)
- [Multiple Chains with Runnables](./03_multiple_chains.py)

## Types of Runnables

```mermaid
flowchart TD
  A[Runnables] --> B[Task Specific Runnables]
  A[Runnables] --> C[Runnable Primitives]
```

**Task Specific Runnables**

- **Definition**: these are **core LangChain components** (like prompt template, LLM, parser) that have been converted into Runnables so that they can be used in pipelines.
- **Purpose**: perform **task-specific** operations like LLM calls, prompting, retrieval etc.
- **Examples**:
  - `ChatOpenAI` → interacts with an OpenAI LLM model.
  - `PromptTemplate` → formats prompts dynamically.
  - `Retriever` → retrieves relevant documents.

**Runnable Primitives**

- **Definition**: these are **fundamental building blocks** for structuring execution logic in AI workflows.
- **Purpose**: they **help orchestrate execution** by defining how different runnables interact (sequentially, parallely, conditionally etc.).
- **Examples**:
  - `RunnableSequence` →
    - Runs steps **in order** (`|` operator).
    - It is a sequential chain of runnables in LangChain that executes each step one after another, passing the output of one step as input to the next.
    - Useful when we need to compose multiple runnables together in a structured workflow.
    - There are no limit on how many runnables we can chain here.
    - [Example](./04_runnable_sequence.py)
    - [Documentation](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableSequence)
  - `RunnableParallel` →
    - Runs multiple steps **simultaneously**.
    - It is a runnable primitive that allows multiple runnables to execute in parallel.
    - Each runnable receives the same input and processes it independently, producing a dictionary of outputs.
    - [Example](./05_runnable_parallel.py)
    - [Documentation](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableParallel)
  - `RunnableBranch` →
    - Implements **conditional execution** (if-else logic).
    - It is a control flow component in LangChain that allows us to conditionally route input data to different chains or runnables based on custom logic.
    - It functions like an `if`/`elif`/`else` block for chains - where we define a set of condition functions, each associated with a runnable (e.g. LLM call, prompt chain, or tool). The first matching condition is executed. If no conditions match, a default runnable is used (if provided).
    - [Documentation](https://reference.langchain.com/python/langchain-core/runnables/branch/RunnableBranch)
  - `RunnableLambda` →
    - Wraps **custom Python functions** into Runnables.
    - It is a runnable primitive that allows us to apply custom Python functions within an AI pipeline, which makes it a **incredibly powerful component**.
    - It acts as a middleware between different AI components, enabling **preprocessing, transformation, API calls, filtering, and post-processing** in a LangChain workflow.
    - [Documentation](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableLambda)
    - [Example](./07_runnable_lambda.py)
  - `RunnablePassthrough` →
    - Just forwards input as output (acts as a placeholder).
    - It is a special runnable primitive that just returns the input as output without modifying it.
    - So, where is it useful? It can be useful in certain scenarios, like in [RunnableSequence example](./04_runnable_sequence.py) we have seen that only the joke explanation gets printed but not the joke. We can use `RunnablePassthrough` to print the joke as well.
    - [Documentation](https://reference.langchain.com/python/langchain-core/runnables/passthrough/RunnablePassthrough)
    - [Example](./06_runnable_passthrough.py)
  - `RunnableMap` →
    - Maps the same input across multiple functions.
    - Same concept as `RunnableParallel`.
    - [Documentation](https://reference.langchain.com/javascript/langchain-core/runnables/RunnableMap)

## LCEL (LangChain Expression Language)

- Which is the most commonly used type of Runnable?
- `RunnableSequence` is the most commonly used type of Runnable. It is used in almost all runnable chains.
- So, LangChain team introduced a special symbol `|` (pipe) which can be used to represent `RunnableSequence`.
- For example: instead of saying `RunnableSequence(r1, r2, r3, ...)`, we can write `r1 | r2 | r3 | ...`.
- This special symbol `|` (pipe) or this form of expression is called as **LCEL (LangChain Expression Language)**.
- It is a declarative way to define chains.
- Resources:
  - https://www.langchain.com/blog/langchain-expression-language
  - https://langchain-opentutorial.gitbook.io/langchain-opentutorial/01-basic/07-lcel-interface#lcel-runnable-protocol
  
