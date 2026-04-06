import streamlit as st
from rag import build_db
from graph import build_graph

st.set_page_config(page_title="Debales AI Assistant", page_icon="🤖")

st.title("🤖 Debales AI Assistant")

@st.cache_resource
def load_system():
    db = build_db()
    graph = build_graph(db)
    return graph, db

graph, db = load_system()

query = st.text_input("Enter your question:")

if st.button("Ask"):
    if query.strip() == "":
        st.warning("Enter a question")
    else:
        with st.spinner("Thinking..."):
            result = graph.invoke({
                "query": query,
                "db": db
            })

            st.success("Answer:")
            st.write(result["answer"])