from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """LangChain is a framework for building applications powered by large language models.

It enables chaining of components, retrieval augmentation, and integration with external data.

Chunking is an important step in building efficient RAG systems.

LangChain is a framework for building applications powered by large language models.

It enables chaining of components, retrieval augmentation, and integration with external data.

Chunking is an important step in building efficient RAG systems.

"""


splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10,
    separators=["\n\n", "\n", ".", " ", ""]
)

chunks = splitter.split_text(text)

for i,chunk in enumerate(chunks):

    print(f'Chunk {i} :\n {chunk}')