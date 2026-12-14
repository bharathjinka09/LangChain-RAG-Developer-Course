from langchain_core.runnables import RunnableLambda

def square(x):
    return x**2

runnable = RunnableLambda(square)

print(runnable.invoke(9))