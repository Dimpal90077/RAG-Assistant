from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import MistralAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# 1. Load PDF
loader = PyPDFLoader(r"C:\Users\hp\Desktop\RAG PROJECT\Documents_loader\deeplearning .pdf")
docs = loader.load()

print("PDF Loaded")

# 2. Split text
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(docs)
print("Chunks created:", len(chunks))

# 3. Embeddings
embeddings = MistralAIEmbeddings()

# 4. Create Vector DB
db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("✅ Vector DB created successfully")