import streamlit as st
from utils import predict_spam

st.set_page_config(page_title="Spam Email Classifier", page_icon="📧")

st.title("📧 Spam Email Classifier")
st.write("Enter an email message to check whether it is spam or not.")

user_input = st.text_area("✉️ Enter your email message here:")

if st.button("Check"):
    if user_input.strip() == "":
        st.warning("Please enter a message!")
    else:
        result = predict_spam(user_input)
        
        if "Spam" in result:
            st.error(f"Result: {result}")
        else:
            st.success(f"Result: {result}")