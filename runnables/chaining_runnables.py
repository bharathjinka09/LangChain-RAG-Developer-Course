from langchain_core.runnables import RunnableLambda

def add_one(x):
    return x+1

def square(y):
    return y**2

chain = RunnableLambda(add_one) | RunnableLambda(square)

print(chain.invoke(5))