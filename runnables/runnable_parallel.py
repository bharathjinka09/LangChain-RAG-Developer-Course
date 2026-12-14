from langchain_core.runnables import RunnableParallel, RunnableLambda,RunnablePassthrough

def square(x):
    return x * x

def cube(x):
    return x * x * x

runnable = RunnableParallel({
    "number":RunnablePassthrough(),
    "square": RunnableLambda(square),
    "cube": RunnableLambda(cube)
})

print(runnable.invoke(3))