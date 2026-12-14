import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma

load_dotenv()

os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')

text = '''
1492 – Christopher Columbus voyage to the Americas marks the beginning of sustained European exploration of the New World. 
1776 – The American Declaration of Independence establishes the United States as an independent nation. 
1789 – The French Revolution begins, leading to major political and social change in France. 
1914–1918 – World War I reshapes Europe and results in millions of casualties. 
1969 – The Apollo 11 Moon Landing marks the first time humans set foot on the Moon.
'''

splitter = RecursiveCharacterTextSplitter(chunk_size=100,chunk_overlap=20)

chunks = splitter.split_text(text)

#for chunk in chunks:
    #print(chunk)

embeddings = OpenAIEmbeddings()

vector_store = Chroma.from_texts(chunks,embedding=embeddings)

query = 'What historical event happened in 1969 ?'

result = vector_store.similarity_search(query,k=3)

for document in result:
    print(document.page_content)