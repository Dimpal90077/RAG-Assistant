import streamlit as st

st.set_page_config(
page_title="Smart RAG Assistant",
page_icon="🤖",
layout="wide"
)

# Custom CSS

st.markdown("""

<style>
.hero {
    background: linear-gradient(90deg,#2563eb,#7c3aed);
    padding: 25px;
    border-radius: 15px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
.metric-card {
    background: #f8fafc;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #e2e8f0;
}
</style>

""", unsafe_allow_html=True)

# Header

st.markdown("""

<div class="hero">
<h1>🤖 Smart RAG Assistant</h1>
<p>AI-Powered Retrieval Augmented Generation System</p>
</div>
""", unsafe_allow_html=True)

# Metrics

col1, col2, col3, col4 = st.columns(4)

with col1:
 st.metric("📄 Documents", "100+")
with col2:
 st.metric("🔍 Retrieved Chunks", "4")
with col3:
 st.metric("🤖 Model", "Mistral")
with col4:
 st.metric("⚡ Search", "ChromaDB")

# Sidebar

with st.sidebar:
 st.title("📚 Project Panel")


st.success("✅ System Ready")

st.subheader("💡 Example Questions")

st.info("""
• What is Data Science?

• Difference between AI and ML?

• What is Machine Learning?

• Explain Neural Networks.

• What is Python used for?
""")

st.subheader("🛠 Tech Stack")

st.write("""
- LangChain
- ChromaDB
- Mistral AI
- Streamlit
- Vector Search
""")


# Chat History

if "messages" not in st.session_state:
  st.session_state.messages = []

for msg in st.session_state.messages:
 with st.chat_message(msg["role"]):
   st.markdown(msg["content"])

# Chat Input

query = st.chat_input(
"💬 Ask anything from your knowledge base..."
)

if query:
 st.session_state.messages.append(
{"role": "user", "content": query}
)


with st.chat_message("user"):
    st.markdown(query)

with st.chat_message("assistant"):

    with st.spinner("🔎 Searching Knowledge Base..."):

        # Your existing RAG logic here
        answer = "Response from RAG system"

        st.markdown(answer)

        st.progress(90)

        st.caption(
            "🎯 Confidence Score: High"
        )

        with st.expander(
            "📄 Retrieved Context"
        ):
            st.write(
                "Retrieved document chunks..."
            )

st.session_state.messages.append(
    {
        "role": "assistant",
        "content": answer
    }
)

