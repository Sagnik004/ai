# Vector Stores

> [!NOTE]
> Vector Stores is one of the many components through which we can create RAG based applications in LangChain. Refer [Document Loaders](../7_document_loaders/README.md), [Text Splitters](../8_text_splitters/README.md), [Retrievers](../10_retrievers/README.md) for other components.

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

- [CampusX](https://youtu.be/k13WK0bxQP0?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- [LangChain reference doc](https://docs.langchain.com/oss/python/integrations/vectorstores/chroma)

## Key Components of RAG

```mermaid
flowchart TD
  A[RAG] --> B[Document Loaders]
  A --> C[Text Splitters]
  A --> D[Vector Databases]
  A --> E[Retrievers]
```

The focus of this section is **Vector Databases**.

## Why Vector Stores?

- **Search by meaning, not exact keywords:** finds relevant results even when the user uses different words, synonyms, or vague phrasing (semantic search).
- **Handles unstructured data:** easily stores and searches messy, real-world data like PDFs, chat logs, images, and audio — not just neat spreadsheet rows and columns.
- **Gives AI a "long-term memory" (RAG):** large Language Models (LLMs) don't know our private company data or recent events. Vector stores let us quickly pull up relevant facts and hand them to the AI right before it answers, which cuts down on hallucinations.
- **Built for speed at scale:** comparing millions of complex meanings takes a lot of math. Vector databases use specialised indexing to return the closest matches in milliseconds.
- **Powers modern recommendations:** helps apps instantly suggest "movies similar to this one" or "products that match this photo".

## What are Vector Stores?

- A vector store is a system designed to store and retrieve data represented as numerical vectors.
- Key features:
  - **Storage:** ensures that vectors and their associated metadata are retained, whether _in-memory_ for quick lookups or _on-disk_ for durability and large scale use.
  - **Similarity Search:** helps retrieve the vectors most similar to a query vector.
  - **Indexing:** provides a data structure or method that enables fast similarity searches on high dimensional vectors (e.g. approximate nearest neighbour lookups).
  - **CRUD Operations:** manage the lifecycle of data — adding new vectors, reading them, updating existing entries, removing outdated vectors.
- Use cases:
  - Semantic Search
  - RAG
  - Recommendation System
  - Image/Multimedia search

## Vector Store vs Vector Database

- **Vector Store:**
  - Typically refers to a lightweight library or service that focuses on storing vectors (embeddings) and performing similarity search.
  - May not include many traditional database features like transactions, rich query languages, or role-based access control.
  - Ideal for prototyping, smaller-scale applications.
  - Examples: FAISS (where we store vectors and can query them by similarity, but we handle persistence and scaling separately).
- **Vector Database:**
  - A full-fledged database system designed to store and query vectors.
  - Offers additional "database-like" features:
    - Distributed architecture for horizontal scaling.
    - Durability and persistence (replication, backup/restore).
    - Metadata handling (schemas, filters).
    - Potential for ACID or near-ACID guarantees.
    - Authentication/authorization and more advanced security.
- Geared for production environments with significant scaling, large datasets.
- Examples: Milvus, Qdrant, Weaviate, Pinecone.

> [!NOTE]
> A vector database is effectively a vector store with extra database features (e.g., clustering, scaling, security, metadata filtering, and durability).

## Vector Stores in LangChain

- **Supported Stores:** LangChain integrates with multiple vector stores (FAISS, Pinecone, Chroma, Qdrant, Weaviate, etc.), giving us the flexibility in scale, features, and deployment.
- **Common Interface:** A uniform Vector Store API lets us swap out one backend (e.g., FAISS) for another (e.g., Pinecone) with minimal code changes.
- **Metadata Handling:** Most vector stores in LangChain allow us to attach metadata (e.g., timestamps, authors) to each document, enabling filter-based retrieval.

Here are the most common methods/APIs in LangChain to work with vector stores:

- `from_documents(...)` or `from_texts(...)`
- `add_documents(...)` or `add_texts(...)`
- `similarity_search(query, k=...)`

## Chroma Vector Store

Chroma is a lightweight, open-source vector database that is especially friendly for local development and small-to-medium-scale production needs.

![Chroma DB Tenancy & Hierarchy](./images/chroma_db_tenancy_hierarchy.png)
*Source : https://www.trychroma.com/*

[Example code](./gcolab_langchain_chroma.ipynb)
