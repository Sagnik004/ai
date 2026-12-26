from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("dl_curriculum.pdf")

docs = loader.load()

print(len(docs))  # 23 (because 23 pages in the PDF document)
print(docs)  # <class 'list'>
