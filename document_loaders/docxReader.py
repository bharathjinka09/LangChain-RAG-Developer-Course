from langchain_community.document_loaders import Docx2txtLoader

url = 'docs/attention_is_all_you_need.docx'

loader = Docx2txtLoader(url)

documents = loader.load()

print(len(documents))

print(documents)