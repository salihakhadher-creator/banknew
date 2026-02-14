import streamlit as st
import pandas as pd
from mistralai import Mistral
import os

# Set page configuration
st.set_page_config(
    page_title="HBDB Banking Bot",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChatMessage {
        padding: 1rem;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Mistral client
api_key = "3CCVJBzyN6vp93lqdrIxBX1OZavAPpal"
client = Mistral(api_key=api_key)

# Load FAQ data
@st.cache_data
def load_faq_data():
    df = pd.read_csv("hbdb_banking_faqs (2) (1).csv")
    return df

# Create context from FAQ data
@st.cache_data
def create_faq_context(df):
    context = "You are a helpful banking assistant for HBDB (Happy Bank Database). Here are the Frequently Asked Questions and Answers:\n\n"
    for idx, row in df.iterrows():
        context += f"Q: {row['Question']}\nA: {row['Answer']}\n\n"
    return context

# Main app
st.title("🏦 HBDB Banking Bot")
st.markdown("### Your Personal Banking Assistant")
st.markdown("---")

# Load data
faq_df = load_faq_data()
faq_context = create_faq_context(faq_df)

# Sidebar info
with st.sidebar:
    st.header("📋 About")
    st.info(
        "This banking bot uses Mistral AI to answer your banking questions about HBDB services. "
        "It has access to our comprehensive FAQ database."
    )
    st.header("📊 FAQ Statistics")
    st.metric("Total FAQs", len(faq_df))
    
    if st.button("📚 View All FAQs"):
        st.session_state.show_faqs = not st.session_state.get("show_faqs", False)

# Display FAQs if requested
if st.session_state.get("show_faqs", False):
    with st.expander("📚 All FAQs"):
        for idx, row in faq_df.iterrows():
            st.write(f"**Q: {row['Question']}**")
            st.write(f"A: {row['Answer']}")
            st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
st.markdown("---")
user_input = st.chat_input("Ask me anything about HBDB banking services...")

if user_input:
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get response from Mistral AI
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Create system message with FAQ context
                messages = [
                    {
                        "role": "system",
                        "content": faq_context + "\nPlease answer the user's question based on the FAQ information provided. If the question is not related to banking or HBDB, politely redirect the user."
                    }
                ]
                
                # Add conversation history
                for msg in st.session_state.messages[:-1]:
                    messages.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
                
                # Get response from Mistral
                response = client.chat.complete(
                    model="mistral-large-latest",
                    messages=messages
                )
                
                assistant_message = response.choices[0].message.content
                st.markdown(assistant_message)
                
                # Add assistant response to history
                st.session_state.messages.append({"role": "assistant", "content": assistant_message})
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.session_state.messages.pop()  # Remove the user message if there was an error

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "HBDB Banking Bot | Powered by Mistral AI"
    "</div>",
    unsafe_allow_html=True
)
