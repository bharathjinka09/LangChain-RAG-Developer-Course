from langchain_community.document_loaders import CSVLoader

url = 'docs/sales_data.csv'

loader = CSVLoader(url)

documents = loader.load()


print(len(documents))

print(documents[0].page_content)