import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

os.environ['OPENAI_API_KEY']=os.getenv('API_KEY')

def llmconnect():
    llm = ChatOpenAI(model='gpt-4o')
    return llm

