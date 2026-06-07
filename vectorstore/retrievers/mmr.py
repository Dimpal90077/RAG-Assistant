from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
from langchain_core.documents import Document

load_dotenv()

docs = [
    Document(
        page_content="Gradient descent is an optimization algorithm used to minimize the loss function in ml models."
        
    ),
    Document(
        page_content="Gradient descent minimize the loss function."
        
    ),
    Document(
        page_content="Gradient Descent is used to optimizition that loss function in ml models."
        
    ),
    Document(page_content="Neural Networks use gredient descent for training the model."),
    Document(page_content="Support Vector Machines are Supervised Learning algorithms")
]

embeddings = MistralAIEmbeddings(
    model="mistral-embed"
)

vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings
    
)
similarity_retriever=vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k":3}

)
print("Similarity Search Results:")
similarity_res=similarity_retriever.invoke("What is gradient descent?")
for i in similarity_res:
    print(i.page_content)
mmr_retriever=vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k":3}
)

print("MMR Search Results:")
mmr_res=mmr_retriever.invoke("What is gradient descent?")
for i in mmr_res:
    print(i.page_content)

# result=vectorstore.similarity_search("python is used in AI",k=2)
# for i in result:
#     print(f"Content: {i.page_content}")
#     print(f"Metadata: {i.metadata}")
# retrive=vectorstore.as_retriever()
# data=retrive.invoke("Explain the use of data science in python")
# print(f"Retrieved Data: {data}")

# for d in data:
#     print(f"Content:{d.page_content}")
#     print(f"Metadata:{d.metadata}")

