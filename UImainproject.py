import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI, MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate

# ==========================

# CONFIG

# ==========================

load_dotenv()

st.set_page_config(
page_title="Smart RAG Assistant",
page_icon="🤖",
layout="wide"
)

# ==========================

# CUSTOM CSS

# ==========================

st.markdown("""

<style>
.main {
    background-color: #f8fafc;
}

.header-box {
    background: linear-gradient(90deg,#2563eb,#7c3aed);
    padding: 25px;
    border-radius: 20px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
</style>

""", unsafe_allow_html=True)

# ==========================

# HEADER

# ==========================

st.markdown("""

<div class='header-box'>
<h1>🤖 Smart RAG Assistant</h1>
<h4>Ask Questions From Your Knowledge Base</h4>
</div>
""", unsafe_allow_html=True)

# ==========================

# SIDEBAR

# ==========================

with st.sidebar:
 st.title("📚 Project Panel")
 st.success("✅ RAG System Connected")
 st.subheader("💡 Sample Questions")
 st.write("""


• What is Data Science?

• Difference between AI and ML?

• What is Machine Learning?

• What is Python used for?

• Explain Neural Networks?
""")


st.divider()

st.subheader("📊 System Info")
st.write("🔹 Vector DB: Chroma")
st.write("🔹 LLM: Mistral")
st.write("🔹 Retrieval: Similarity Search")


# ==========================

# LOAD MODELS

# ==========================

embedding_model = MistralAIEmbeddings()

llm = ChatMistralAI(
model="mistral-large-latest"
)

vectorstore = Chroma(
persist_directory="chroma_db",
embedding_function=embedding_model
)

retriever = vectorstore.as_retriever(
search_kwargs={"k": 4}
)

prompt_template = ChatPromptTemplate.from_messages([
(
"system",
"""You are a helpful AI assistant.

Use only the provided context to answer the question.

If the answer is not present in the context, say:
I don't know the answer.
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

# ==========================

# CHAT HISTORY

# ==========================

if "messages" not in st.session_state:
 st.session_state.messages = []
for msg in st.session_state.messages:
 with st.chat_message(msg["role"]):
  st.markdown(msg["content"])

# ==========================

# USER INPUT

# ==========================

query = st.chat_input("💬 Ask anything from your documents...")

if query:
 st.session_state.messages.append(
    {
        "role": "user",
        "content": query
    }
)

with st.chat_message("user"):
    st.markdown(query)

with st.chat_message("assistant"):

    with st.spinner("🔎 Searching Documents..."):

        try:
            docs = retriever.invoke(query)

            if docs:

                context = "\n\n".join(
                    [doc.page_content for doc in docs]
                )

                prompt = prompt_template.invoke({
                    "context": context,
                    "question": query
                })

                response = llm.invoke(prompt)

                answer = response.content

                st.markdown(answer)

                st.progress(90)
                st.caption("🎯 Confidence: High")

                with st.expander("📄 Retrieved Context"):
                    st.write(context)

            else:
                answer = "⚠️ No relevant document found."
                st.warning(answer)

        except Exception as e:
            answer = f"❌ Error: {str(e)}"
            st.error(answer)

st.session_state.messages.append(
    {
        "role": "assistant",
        "content": answer
    }
)

