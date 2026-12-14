from langchain_text_splitters import CharacterTextSplitter

sent = 'My name is John Doe . I am a Computer Science Engineer . I love Gen AI and also love sharing knowledge'

splitter = CharacterTextSplitter(chunk_size=30,chunk_overlap=10,separator=' ')

chunks = splitter.split_text(sent)

for chunk in chunks:
    print(chunk)