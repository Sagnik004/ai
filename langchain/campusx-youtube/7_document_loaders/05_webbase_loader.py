from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import WebBaseLoader

load_dotenv()

# 1. Setup model, prompt, parser
model_openai = ChatOpenAI(model="gpt-5.6-luna")

prompt = PromptTemplate(
    template="Answer the following question:\n{question}\nfrom the following text:\n{text}",
    input_variables=["question", "text"],
)

parser = StrOutputParser()

# 2. Load document from webpage
url = "https://www.flipkart.com/apple-macbook-air-m5-2026-m5-16-gb-1-tb-ssd-tahoe-mdhj4hn-a/p/itmb44260ca18723?pid=COMHZQX48G9THDFN&marketplace=FLIPKART&lid=LSTCOMHZQX48G9THDFNZK6XTB&q=macbook+air&fm=Search&pageUID=1798291283687"

loader = WebBaseLoader(web_path=url)

docs = loader.load()
site_content = docs[0].page_content

# 3. Form a chain to ask a question on the fetched site content
chain = prompt | model_openai | parser

response = chain.invoke(
    {"question": "What is the display type of the product?", "text": site_content}
)
print(response)
