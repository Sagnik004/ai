from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path="Social_Network_Ads.csv")

docs = loader.load()

print(
    len(docs)
)  # 400 (because total 400 rows in the CSV file - one Document object per row)
print(docs[0])
"""
page_content='User ID: 15624510
Gender: Male
Age: 19
EstimatedSalary: 19000
Purchased: 0' metadata={'source': 'Social_Network_Ads.csv', 'row': 0}
"""
