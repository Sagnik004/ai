from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path="books",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

docs = loader.load()

print(len(docs))  # 1175 (because total 1175 pages in all the PDF documents combined)
print(docs[0].page_content)
print(docs[0].metadata)
