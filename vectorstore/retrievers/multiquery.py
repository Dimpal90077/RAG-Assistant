from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
from langchain_classic.retrievers import MultiQueryRetriever
from langchain_mistralai import ChatMistralAI
from langchain_core.documents import Document

load_dotenv()

docs = [
    Document(page_content="Gradient descent is an optimization algorithm used to minimize the loss function in ML models."),
    Document(page_content="Gradient descent minimizes the loss function."),
    Document(page_content="Gradient descent is used to optimize loss functions in ML models."),
    Document(page_content="Neural Networks use gradient descent for training the model."),
    Document(page_content="Support Vector Machines are supervised learning algorithms.")
]

# Embeddings
embeddings = MistralAIEmbeddings()

# First create vectorstore
vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
)

# Then create retriever
retriever = vectorstore.as_retriever()

# LLM
llm = ChatMistralAI(
    model="mistral-large-latest"
)

# Multi Query Retriever
multi_query_retriever = MultiQueryRetriever.from_llm(
    retriever=retriever,
    llm=llm
)

query = "What is gradient descent?"

results = multi_query_retriever.invoke(query)

print("------ Multi-Query Search Results -------")

for doc in results:
    print(doc.page_content)