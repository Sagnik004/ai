# Document Loaders

> [!NOTE]
> Document Loaders is one of the many components through which we can create RAG based applications in LangChain. Refer [Text Splitters](../8_text_splitters/README.md), [Vector Stores](../9_vector_stores/README.md), [Retrievers](../10_retrievers/README.md) for other components.

## Project Setup

Create new venv (alternatively initialize as an `uv` managed project) & activate it:

```shell
python -m venv .venv
.\.venv\Scripts\activate.bat # Windows specific command
```

Now create [requirements.txt](./requirements.txt) with the required dependencies.

Install dependencies with `pip install -r requirements.txt` command.

Create `.env` file and add the required secrets like `OPENAI_API_KEY` etc.

> [!IMPORTANT]
> This section currently uses `langchain-community` package, but the package has been [deprecated](https://github.com/langchain-ai/langchain-community/issues/674). In future, this section will have to be updated.

## Resources

- [CampusX](https://youtu.be/bL92ALSZ2Cg?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0)
- LangChain reference docs:
  - https://reference.langchain.com/python/langchain-community/document_loaders
  - https://docs.langchain.com/oss/python/integrations/document_loaders

## Key Components of RAG

```mermaid
flowchart TD
  A[RAG] --> B[Document Loaders]
  A --> C[Text Splitters]
  A --> D[Vector Databases]
  A --> E[Retrievers]
```

The focus of this section is **Document Loaders**.

## Types of Document Loaders

There are a lot of Document Loaders in LangChain.

Few of the key ones and mostly used ones are:

- [TextLoader](https://reference.langchain.com/python/langchain-community/document_loaders/text/TextLoader): load text file.
- [PyPDFLoader](https://reference.langchain.com/python/langchain-community/document_loaders/pdf/PyPDFLoader): load and parse a PDF file using `pypdf` library.
- [DirectoryLoader](https://reference.langchain.com/python/langchain-community/document_loaders/directory/DirectoryLoader): load from a directory.
- [WebBaseLoader](https://reference.langchain.com/python/langchain-community/document_loaders/web_base/WebBaseLoader): fetches web pages over HTTP and parses their HTML.
- [CSVLoader](https://reference.langchain.com/python/langchain-community/document_loaders/csv_loader/CSVLoader): load `csv` file.

## What are Document Loaders?

**Document Loaders** are components in LangChain used to load data from various sources into a standardized format (usually as _Document objects_), which can then be used for chunking, embedding, retrieval, and generation.

Through Document Loaders different document types are converted to a standardized [Document object](https://reference.langchain.com/python/langchain-core/documents/base/Document).

Document structure:

```python
Document(
  page_content="The actual text content",
  metadata={"source": "filename.pdf", ...}
)
```

## [TextLoader](https://reference.langchain.com/python/langchain-community/document_loaders/text/TextLoader)

- It is a simple and commonly used document loader in LangChain that reads plain text (`.txt`) files and converts them into LangChain document objects.
- Use case:
  - Ideal for loading chat logs, scraped text, transcripts, code snippets, or any plain text data into a LangChain pipeline.
- Limitation:
  - Works only with `.txt` files.
- [Example code](./01_text_loader.py).

## [PyPDFLoader](https://reference.langchain.com/python/langchain-community/document_loaders/pdf/PyPDFLoader)

- It is used to load content from PDF files and convert each page into a Document object.

```python
[
  Document(page_content="Text from page 1", metadata={"page": 0, "source": "filename.pdf"}),
  Document(page_content="Text from page 2", metadata={"page": 1, "source": "filename.pdf"}),
  ...
]
```

- `pypdf` library must be installed (available in `requirements.txt`).
- `PyPDFLoader` can be used when our PDF contains plain & simple textual data.
- Limitation:
  - It uses the `PyPDF` library under the hood - not great with scanned PDFs or complex layouts.
- `PyPDFLoader` is **not** the only PDF loader, there are many others available. Given below is a list of few with use cases.

| Use Case                       | Recommended Loader                                   |
| ------------------------------ | ---------------------------------------------------- |
| Simple, clean PDFs             | `PyPDFLoader`                                        |
| PDFs with tables/columns       | `PDFPlumberLoader`                                   |
| Scanned/image PDFs             | `UnstructuredPDFLoader` or `AmazonTextractPDFLoader` |
| Need layout and image data     | `PyMuPDFLoader`                                      |
| Want best structure extraction | `UnstructuredPDFLoader`                              |

## [DirectoryLoader](https://reference.langchain.com/python/langchain-community/document_loaders/directory/DirectoryLoader)

- It is a document loader that lets us load multiple documents from a directory (folder) of files.

| Glob Pattern   | What It Loads                          |
| -------------- | -------------------------------------- |
| `"**/*.txt"`   | All `.txt` files in all subfolders     |
| `"*.pdf"`      | All `.pdf` files in the root directory |
| `"data/*.csv"` | All `.csv` files in the `data/` folder |
| `"**/*"`       | All files (any type, all folders)      |

`**` = recursive search through subfolders.

- [Example code](./03_directory_loader.py)

## Load vs Lazy Load

- ✅ `load()`:
  - **Eager Loading** (loads everything at once).
  - Returns: A **list of `Document` objects**.
  - Loads all documents **immediately** into memory.
  - Best when:
    - The number of documents is small.
    - We want everything loaded upfront.
- 🌀 `lazy_load()`:
  - **Lazy Loading** (loads on demand).
  - Returns: A **generator** of `Document` objects.
  - Documents are **not all loaded at once**; they're fetched one at a time as needed.
  - Best when:
    - We're dealing with **large documents or lots of files**.
    - We want **stream** processing (e.g., chunking, embedding) without using lots of memory.
  - [Example](./04_directory_loader_lazy_load.py)

## [WebBaseLoader](https://reference.langchain.com/python/langchain-community/document_loaders/web_base/WebBaseLoader)

- **WebBaseLoader** is used to load and extract text content from web pages (URLs).
- It uses BeautifulSoup under the hood to parse HTML and extract visible text.
- **When to Use:**
  - For blogs, news articles, or public websites where the content is primarily text-based and static.
- **Limitations:**
  - Doesn’t handle JavaScript-heavy pages well (use **SeleniumURLLoader** for that).
  - Loads only static content (what's in the HTML, not what loads after the page renders).
- `beautifulsoup4` package must be installed (refer [requirements.txt](./requirements.txt)).
- [Example code](./05_webbase_loader.py)

## [CSVLoader](https://reference.langchain.com/python/langchain-community/document_loaders/csv_loader/CSVLoader)

- It is a document loader which is used to load CSV files into LangChain document objects — one per row by default.
- [Example code](./06_csv_loader.py)

## Custom Document Loader

- Suppose we have a data source that is not covered in the Document Loaders available in LangChain.
- In that case we can create our own Custom Document Loader.
- [Reference](https://leyaa.ai/codefly/learn/langchain/part-2/langchain-custom-document-loaders)
