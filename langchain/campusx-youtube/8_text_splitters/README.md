# Text Splitters

> [!NOTE]
> Text Splitters is one of the many components through which we can create RAG based applications in LangChain. Refer [Document Loaders](../7_document_loaders/README.md), [Vector Stores](../9_vector_stores/README.md), [Retrievers](../10_retrievers/README.md) for other components.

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

- [CampusX](https://youtu.be/SEWS9P4ODmc?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- [LangChain reference doc](https://reference.langchain.com/python/langchain-text-splitters)

## Key Components of RAG

```mermaid
flowchart TD
  A[RAG] --> B[Document Loaders]
  A --> C[Text Splitters]
  A --> D[Vector Databases]
  A --> E[Retrievers]
```

The focus of this section is **Text Splitters**.

## What is Text Splitting?

- It is the process of breaking large chunks of texts like articles, PDFs, HTML pages, or books, into smaller, manageable pieces (chunks) that an LLM can handle effectively.

```mermaid
flowchart LR
  A[Large Text] --> B[Chunk 1]
  A --> C[Chunk 2]
  A --> D[Chunk 3]

  subgraph Chunks
    B
    C
    D
  end
```

## Why Text Splitting?

- **Overcoming model limitations:** many embedding & language models have maximum input size constraints. Splitting allows us to process documents that would otherwise exceed these limits.
- **Downstream tasks:** text splitting improves nearly every LLM powered task.

| Task                | Why Splitting Helps                             |
| ------------------- | ----------------------------------------------- |
| **Embedding**       | Short chunks yield more accurate vectors        |
| **Semantic Search** | Search results point to focused info, not noise |
| **Summarization**   | Prevents hallucination and topic drift          |

- **Optimizing computational resources:** working with smaller chunks of text can be more memory efficient and allow for better parallelization of processing tasks.

## Types of Text Splitters

```mermaid
flowchart TD
  A[Text Splitters] --> B[Length Based]
  A --> C[Text Structure Based]
  A --> D[Document Structure Based]
  A --> E[Semantic Meaning Based]
```

### [Length Based Text Splitting](https://reference.langchain.com/python/langchain-text-splitters/character/CharacterTextSplitter)

- Breaks large documents into chunks based on a fixed size.
- Usually measured in characters or tokens rather than paragraphs, sentences, or meaning.
- It is the most simple type of text splitter, both in terms of understanding as well as implementing. And, it is quite fast as well.
- However, the biggest disadvantage of length based text splitter is it ignores semantic meaning and natural boundaries, grammar or structure, cutting text blindly at fixed character or token counts. This might lead to chunks with half a thought and hurting downstream embeddings, retrieval recall, and LLM answers. **Chunk Overlap** can help somewhat with the abrupt boundary.
- Hence, even though it is simple and fast, it is still not used much in real world.

![Length Based Text Splitting](./images/Length-Based-Text-Splitting.png)

- [Example code](./01_length_based.py)

### [Text Structure Based Text Splitting](https://reference.langchain.com/python/langchain-text-splitters/character/RecursiveCharacterTextSplitter)

- This technique considers the fact that any text inherently follows a structure, i.e., the entire text is organized in a specific structure.
- For example: the text is first organized into paragraphs, each paragraph contains sentences, and within sentences it is organized as texts.
- This hierarchy of structing is leveraged in this technique.
- The name of this technique in LangChain world is: **[RecursiveCharacterTextSplitter](https://reference.langchain.com/python/langchain-text-splitters/character/RecursiveCharacterTextSplitter)**.
- This technique tried to chunk based on paragraphs (`\n\n`) first, if not possible then at line (`\n`) level, then at word (`' '`) level, and finally at (`''`) character level.
- It is quite extensively used in the real world.
- [Example code](./02_text_structure_based.py)

### Document Structure Based Text Splitting

- In [text structure based splitting](#text-structure-based-text-splitting) we have seen how it relies on generic prose formatting, such as paragraph breaks, line breaks, spaces, and character limits to keep sentences and words intact regardless of what kind of file the text came from.
- But what about special texts? Like markdown files, or a Python code file?
- Applying generic text structure based splitting here will not be much useful.
- This is where **Document Structure Based Text Splitting** comes into picture. It is an extension of `RecursiveCharacterTextSplitter`.
- Document Structure Based Splitting relies on **format-specific syntax**, such as Markdown headers (`#`, `##`), HTML tags (`<div>`, `<p>`), or programming language blocks (`class`, `def`) to keep the logical structure and context of the original document intact.
- [Example code](./03_python_code_splitting.py)

### Semantic Meaning Based Text Splitting

- It groups text by topic shifts using embedding similarity instead of fixed character or token counts.
- How it works?
  - **Sentence segmentation**: Breaks a document into sentences (often with a sliding window/context around neighboring sentences).
  - **Embedding comparison**: Computes embeddings and measures semantic distance/similarity between consecutive sentence groups.
  - **Breakpoint splitting**: Opens a new chunk wherever the semantic jump crosses a threshold.
- It is part of an experimental feature. `langchain-experimental` has been archived as of June 24, 2026. In March 2026, LangChain maintainers explicitly closed a feature request to move SemanticChunker into a non-experimental package as "not planned".
- [LangChain docs](https://docs.langchain.com/oss/python/langchain/chunking#chunk-by-meaning)
- [Example code](./04_semantic_meaning_based.py)
