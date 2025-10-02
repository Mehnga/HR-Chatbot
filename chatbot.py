# HR Chatbot with Streamlit Interface

import streamlit as st
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import HuggingFacePipeline
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

# Page configuration
st.set_page_config(page_title="HR Chatbot", page_icon="💼", layout="centered")

# Load and setup chatbot (cached to run only once)
@st.cache_resource
def setup_chatbot():
    """Initialize the chatbot components"""
    
    pdf_file = "Demo_Company_HR_Policies_Updated.pdf"
    
    if not os.path.exists(pdf_file):
        st.error(f"PDF file not found: {pdf_file}")
        st.stop()
    
    # Load PDF
    with st.spinner("Loading PDF..."):
        loader = PyPDFLoader(pdf_file)
        documents = loader.load()
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)
    
    # Create embeddings
    with st.spinner("Creating embeddings..."):
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        vector_store = FAISS.from_documents(chunks, embeddings)
    
    # Setup AI model
    with st.spinner("Loading AI model (first time may take a few minutes)..."):
        model_name = "google/flan-t5-base"
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        
        pipe = pipeline(
            "text2text-generation",
            model=model,
            tokenizer=tokenizer,
            max_length=512,
            temperature=0.1,
            do_sample=False
        )
        
        llm = HuggingFacePipeline(pipeline=pipe)
    
    return vector_store, llm

def get_answer(question, vector_store, llm):
    """Get answer for a question"""
    
    # Find relevant documents
    relevant_docs = vector_store.similarity_search(question, k=3)
    
    # Combine context
    context = ""
    for doc in relevant_docs:
        context += doc.page_content + "\n\n"
    
    # Create prompt
    prompt = f"""Answer the question based on the HR policy information.

Context: {context}

Question: {question}

Answer:"""
    
    # Get response
    response = llm(prompt)
    return response

# Main app
def main():
    st.title("HR Chatbot")
    st.write("Ask questions about company HR policies")
    
    # Setup chatbot
    try:
        vector_store, llm = setup_chatbot()
        st.success("Chatbot ready")
    except Exception as e:
        st.error(f"Error setting up chatbot: {e}")
        st.stop()
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your question here"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = get_answer(prompt, vector_store, llm)
                    st.write(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"Error: {e}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    # Sidebar
    with st.sidebar:
        st.header("About")
        st.write("This chatbot answers questions about HR policies using AI.")
        
        st.header("Example Questions")
        st.write("- What is the vacation policy?")
        st.write("- How many sick days do I get?")
        st.write("- What are the working hours?")
        
        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.rerun()

if __name__ == "__main__":
    main()
