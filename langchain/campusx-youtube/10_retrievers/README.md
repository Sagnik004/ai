# Retrievers

> [!NOTE]
> Retrievers is one of the many components through which we can create RAG based applications in LangChain. Refer [Document Loaders](../7_document_loaders/README.md), [Text Splitters](../8_text_splitters/README.md), [Vector Stores](../9_vector_stores/README.md) for other components.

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

- [CampusX](https://youtu.be/pJdMxwXBsk0?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- [LangChain reference doc](https://reference.langchain.com/python/langchain-community/retrievers)

## Key Components of RAG

```mermaid
flowchart TD
  A[RAG] --> B[Document Loaders]
  A --> C[Text Splitters]
  A --> D[Vector Databases]
  A --> E[Retrievers]
```

The focus of this section is **Retrievers**.

## What are Retrievers?

- A retriever is a component in LangChain that fetches relevant documents from a data source in response to a users query.
- There are multiple types of retrievers.
- All retrievers in LangChain are runnables.

```mermaid
flowchart TD
  Q{Query} --> R[Retriever]
  R --> DS((Data Source))
  R --> D@{ shape: docs, label: "Document" }

  style DS fill:#fce89d,stroke:#333,stroke-width:1.5px
  style R fill:#b5f0c0,stroke:#333,stroke-width:1.5px
  style Q fill:#a8d4ff,stroke:#333,stroke-width:1.5px
  style D fill:#ffcbc4,stroke:#333,stroke-width:1.5px
```

## Types of Retrievers

We can classify retrievers under two categories -

1. Depends on type of **Data Source**, like WikipediaRetriever, Vector Store Retriever, ArxivRetriever.
2. Depends on type of **Search Stragegy**, like Maximal Marginal Relevance (MMR), MultiQueryRetriever, ContextualCompressionRetriever.

## [WikipediaRetriever](https://reference.langchain.com/python/langchain-community/retrievers/wikipedia/WikipediaRetriever)

- It queries the Wikipedia API to fetch relevant content for a given query.
- 🔧 How it works?
  - We give it a query (e.g. "Albert Einstein").
  - It sends the query to Wikipedia's API.
  - It retrieves the **most relevant articles** (mostly it is keyword search, and not a semantic search).
  - It returns them as LangChain `Document` objects.

## [VectorStoreRetriever](https://reference.langchain.com/python/langchain-core/vectorstores/base/VectorStoreRetriever)

- It is the most common type of retriever.
- It lets us search and fetch documents from a vector store based on semantic similarity using vector embeddings.

**⚙️ How it works?**

- We store our documents in a **vector store** (like FAISS, Chroma, Weaviate).
- Each document is converted into a **dense vector** using an **embedding model**.
- When user enters a query:
  - It is also turned into a vector.
  - The retriever compares the query vector with the stored vectors.
  - It retrives the _top-k_ most similar ones.

**What is the difference between using a Retriever with a vector store vs directly using `similarity_search` of vector store seen in section 9?**

- If we take the very basic use case where we want to get the top k results based on the default search criteria, then there is not much difference between them. But since retriever is a runnable, we can create chain using Retriever way, which we can't do with vector store `similarity_search`.
- However, the bigger difference we will see is when we need to use different searching techniques for retrieval. Then vector store `similarity_search` will not work, we will have to go with retrievers in that scenario.
- Hence, with retriever we can implement advanced search strategies, which is not possible with vector store `similarity_search`.

## [Maximal Marginal Relevance (MMR)](https://reference.langchain.com/python/langchain-community/retrievers/zep/SearchType/mmr)

> How can we pick results that are not only relevant to the query but also different from each other?

MMR is an information retrieval algorithm designed to reduce redundancy in the retrieved results while maintaining high relevance to the query.

🤔 **Why MMR Retriever?**

In regular similarity search, we may get documents that are:

- All very similar to each other.
- Repeating the same info.
- Lacking diverse perspectives.

MMR Retriever avoids that by:

- Picking the **most relevant document** first.
- Then picking the next most relevant **and least similar** to already selected docs.
- And, so on...

This helps especially in RAG pipelines where:

- We want our context window to contain **diverse but still relevant information**.
- Especially useful when documents are semantically overlapping.

## [MultiQueryRetriever](https://reference.langchain.com/python/langchain-classic/retrievers/multi_query/MultiQueryRetriever)

> Sometimes a single query might not capture all the ways information is phrased in our documents.

For example: if user asks, "how can I stay healthy?"

This could mean:

- What should I eat?
- How often should I exercise?
- How can I manage stress?

A simple similarity search might **miss documents** that talk about those things but don't use the word "healthy".

**How it works?**

- Takes the original query (which can be ambigous or cover a broad topic).
- Uses an LLM to generate multiple semantically different versions of the same query.
- Performs retrieval for each of the sub-query.
- Combines and deduplicates the results.

## [ContextualCompressionRetriever](https://reference.langchain.com/python/langchain-classic/retrievers/contextual_compression/ContextualCompressionRetriever)

It is an advanced retriever that improves retrieval quality by compressing documents after retrieval — keeping only the relevant content based on users query.

❓ **Query:**

> What is photosynthesis?

📄 **Retrieved Document (by a traditional retriever):**

> _"The Grand Canyon is a famous natural site._
> _Photosynthesis is how plants convert light into energy._
> _Many tourists visit it every year."_

❌ **Problem:**

- The retriever returns the **entire paragraph**.
- Only **one sentence** is actually relevant to the query.
- The rest is **irrelevant noise** that wastes context window and may confuse the LLM.

✅ **What Contextual Compression Retriever does:**

> Returns only the relevant part, e.g. "Photosynthesis is how plants convert light into energy".

⚙️ **How it works?**

- **Base Retriever** (e.g. FAISS, Chroma) retrieves N documents.
- A **compressor** (usually an LLM) is applied to each document.
- The compressor keeps **only the parts relevant to the query**.
- Irrelevant content is discarded.

✅ **When to use**

- Our documents are **long and contains mixed information**.
- We want to **reduce context length** for LLMs.
- We need to **improve answer accuracy** in RAG pipelines.

[Example code](./langchain_retrievers.ipynb)

