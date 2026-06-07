from dotenv import load_dotenv
from langchain_mistralai import MistralAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# Embeddings (IMPORTANT FIX)
embeddings = MistralAIEmbeddings()
# Load DB
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# Retriever
retriever = db.as_retriever(search_kwargs={"k": 3})

query = "what is deep learning"

# ✅ NEW METHOD (recommended)
docs = retriever.invoke(query)

for i, doc in enumerate(docs, 1):
    print(f"\nResult {i}")
    print(doc.page_content[:500])