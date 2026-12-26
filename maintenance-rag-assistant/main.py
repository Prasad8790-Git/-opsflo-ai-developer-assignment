from pathlib import Path
import streamlit as st

from document_loader import load_documents
from chunking import split_documents
from embeddings import get_embedding_function
from vector_store import get_vector_store, index_documents
from retriever import retrieve
from llm_handler import generate_answer
from logging_utils import log_interaction

st.set_page_config(page_title="Maintenance Helpdesk", page_icon="🛠️", layout="wide")

st.title("Maintenance Helpdesk")
st.caption("A small document-based assistant for routine equipment maintenance.")

with st.sidebar:
    st.subheader("Knowledge base")
    st.write("Documents are stored locally in the `documents/` folder.")
    st.write("Embedding model: `all-MiniLM-L6-v2`")
    st.write("Local LLM: Ollama (`llama3.2`)")
    if st.button("Rebuild knowledge base", use_container_width=True):
        with st.spinner("Reading documents and updating the index..."):
            docs = load_documents()
            if not docs:
                st.error("No .txt documents found in the documents folder.")
            else:
                chunks = split_documents(docs)
                store = get_vector_store(get_embedding_function())
                index_documents(store, chunks)
                st.success(f"Indexed {len(docs)} documents into {len(chunks)} chunks.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Retrieved document excerpts"):
                for i, item in enumerate(message["sources"], 1):
                    st.markdown(f"**{i}. {item['source']}**  ·  distance: `{item['distance']:.4f}`")
                    st.write(item["text"])

question = st.chat_input("Ask a maintenance question...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            embedding_fn = get_embedding_function()
            store = get_vector_store(embedding_fn)
            results = retrieve(store, question, k=4)

            if not results:
                answer = "I couldn't find relevant information in the maintenance documents, so I can't give a reliable answer."
            else:
                answer = generate_answer(question, results)

            st.markdown(answer)
            with st.expander("Retrieved document excerpts", expanded=True):
                if not results:
                    st.write("No document chunks were retrieved.")
                for i, item in enumerate(results, 1):
                    st.markdown(f"**{i}. {item['source']}**  ·  distance: `{item['distance']:.4f}`")
                    st.write(item["text"])

            log_interaction(question, results, answer)
            st.session_state.messages.append({
                "role": "assistant", "content": answer, "sources": results
            })
        except Exception as exc:
            st.error(f"Something went wrong: {exc}")
            st.info("Check the setup instructions in README.md, especially that Ollama is running and the model is installed.")
