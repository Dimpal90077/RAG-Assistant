from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()
Loader=PyPDFLoader(r"C:\Users\hp\Desktop\RAG PROJECT\Documents_loader\deeplearning .pdf")
docs=Loader.load()
splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""]
)
chunks=splitter.split_documents(docs)
temp=ChatPromptTemplate.from_messages([
    ("system","you are a helpul AI Assistant that helps users to summaries the content of documents"),
    ("human","{Loader}")
])
llm = ChatMistralAI(
    model="mistral-large-latest",
)

prompt=temp.format_messages(Loader=docs[0].page_content)

response = llm.invoke(prompt)
print(response.content)