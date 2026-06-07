from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI, MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

# Embedding Model
embedding_model = MistralAIEmbeddings()

# LLM
llm = ChatMistralAI(
    model="mistral-large-latest"
)

# Load Chroma Database
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embedding_model
)

# Retriever
retriever = vectorstore.as_retriever(
    search_kwargs={
        "k": 4,
        # "fetch_k": 10,
        # "lambda_mult": 0.5
    }
)

# Prompt Template
prompt_template = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a helpful AI assistant.

Use only the provided context to answer the question.

If the answer is not present in the context, say:
"I don't know the answer."
"""
    ),
    (
        "human",
        """Context:
{context}

Question:
{question}
"""
    )
])

print("------ RAG System Created Successfully ------")
print("Press 0 to Exit")

while True:
    query = input("Enter your Question: ")

    if query == "0":
        print("Exiting...")
        break

    try:
        # Retrieve Documents
        docs = retriever.invoke(query)

        if not docs:
            print("No relevant documents found.")
            continue

        # Create Context
        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        # Create Prompt
        prompt = prompt_template.invoke({
            "context": context,
            "question": query
        })

        # Generate Response
        response = llm.invoke(prompt)

        print("\nAnswer:")
        print(response.content)

    except Exception as e:
        print(f"\nError: {e}")