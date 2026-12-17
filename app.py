import streamlit as st
from agent import resolve

st.title("Quick Commerce Complaint Resolver")
customer = st.selectbox("Logged in customer (demo)", ["C1","C2","C3"])
order_id = st.text_input("Order ID", "Z101")
message = st.text_area("Complaint", "My bread was not in the bag")
if st.button("Submit"):
    if not message.strip():
        st.warning("Please type your complaint.")
    else:
        try:
            result = resolve(message[:500], order_id.strip().upper(), customer)
            st.success(result["reply"])
            st.json(result)
        except Exception as e:
            print(e)
            st.error("Service is busy or not set up correctly. Please try again.")
