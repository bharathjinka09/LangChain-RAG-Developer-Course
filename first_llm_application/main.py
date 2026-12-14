from connect import llmconnect

llm = llmconnect()

response = llm.invoke('How python is useful in creating LLM Applications? What are the frameworks that are popular in creating llm applications ? ')

print(response.content)


