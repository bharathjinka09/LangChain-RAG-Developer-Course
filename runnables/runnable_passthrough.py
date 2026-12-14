from langchain_core.runnables import RunnablePassthrough

runnable = RunnablePassthrough()

print(runnable.invoke("Hello RAG"))