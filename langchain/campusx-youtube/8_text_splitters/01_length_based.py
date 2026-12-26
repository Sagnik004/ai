from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

# 1. Load the document where the text is stored
loader = PyPDFLoader("dl_curriculum.pdf")

docs = loader.load()

# 2. Define the text splitter
splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=0, separator="")

# 3. Split text on the document text
result = splitter.split_documents(docs)
print(result[0])
"""
page_content='CampusX Deep Learning Curriculum
A. Artificial Neural Network and how to improve them
1. Biological' 

metadata={'producer': 'Skia/PDF m131 Google Docs Renderer', 'creator': 'PyPDF', 'creationdate': '', 'title': 'Deep Learning Curriculum', 'source': 'dl_curriculum.pdf', 'total_pages': 23, 'page': 0, 'page_label': '1'}
"""
