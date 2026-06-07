from langchain_community.document_loaders import PyPDFLoader 
from langchain_text_splitters import TokenTextSplitter
Loader=PyPDFLoader("Documents_Loader/GRU.pdf")
docs=Loader.load()
splitter=TokenTextSplitter(chunk_size=100, chunk_overlap=10)
chunks=splitter.split_documents(docs)
print(chunks[0])