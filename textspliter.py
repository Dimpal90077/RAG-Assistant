from langchain_community.document_loaders import TextLoader  
from langchain_text_splitters import CharacterTextSplitter
splitter=CharacterTextSplitter(separator="\n", chunk_size=10, chunk_overlap=1)
Loader=TextLoader("Documents_Loader/note.txt")
docs=Loader.load()
chunks=splitter.split_documents(docs)
for i  in chunks:
    print(i.page_content)
print()
print()
print()