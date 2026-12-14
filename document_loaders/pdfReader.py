from langchain_community.document_loaders import PyPDFLoader

url = 'docs/microsoft_excel_guide.pdf'

loader = PyPDFLoader(url)

documents = loader.load()

print(len(documents))

for document in documents:
    print('-'*50)
    print(document.page_content)