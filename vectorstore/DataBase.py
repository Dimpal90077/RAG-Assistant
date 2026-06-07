from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
from langchain_core.documents import Document

load_dotenv()

docs = [
    Document(
        page_content="python is widely used in AI and ML",
        metadata={"source": "AI and ML book"}
    ),
    Document(
        page_content="python is used in web development",
        metadata={"source": "Web Development Book"}
    ),
    Document(
        page_content="python is used in data science",
        metadata={"source": "Data Science Book"}
    )
]

embeddings = MistralAIEmbeddings(
    model="mistral-embed"
)

vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="chroma_db"
)
result=vectorstore.similarity_search("python is used in AI",k=2)
for i in result:
    print(f"Content: {i.page_content}")
    print(f"Metadata: {i.metadata}")
retrive=vectorstore.as_retriever()
data=retrive.invoke("Explain the use of data science in python")
print(f"Retrieved Data: {data}")

for d in data:
    print(f"Content:{d.page_content}")
    print(f"Metadata:{d.metadata}")

# from dotenv import load_dotenv
# from langchain_chroma import Chroma
# from langchain_mistralai import MistralAIEmbeddings
# from langchain_core.documents import Document
# import shutil
# import os

# load_dotenv()

# if os.path.exists("chroma_db"):
#     shutil.rmtree("chroma_db")

# docs = [
#     Document(
#         page_content="python is widely used in AI and ML",
#         metadata={"source": "AI and ML book"}
#     ),
#     Document(
#         page_content="python is used in web development",
#         metadata={"source": "Web Development Book"}
#     ),
#     Document(
#         page_content="python is used in data science",
#         metadata={"source": "Data Science Book"}
#     )
# ]

# embeddings = MistralAIEmbeddings(
#     model="mistral-embed"
# )

# vectorstore = Chroma.from_documents(
#     docs,
#     embeddings,
#     persist_directory="chroma_db"
# )

# results = vectorstore.similarity_search(
#     "python is used in AI",
#     k=2
# )

# for doc in results:
#     print(doc.page_content)
#     print(doc.metadata)

# retriever = vectorstore.as_retriever(
#     search_kwargs={"k": 2}
# )

# docs = retriever.invoke(
#     "Explain the use of web development in python"
# )

# for doc in docs:
#     print(doc.page_content)
#     print(doc.metadata)