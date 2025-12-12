import streamlit as st
from generator import generate_email

st.set_page_config(
    page_title="AI Email Generator",
    layout="centered"
)

st.title("📧 AI Email Generator") 
st.write("Generate professional customer support emails using LLMs based on customer queries.") 

# --- Input Section ---
user_query = st.text_area("Enter Customer Message:", height=200, placeholder="Type customer query here...") 
tone = st.selectbox("Select tone:", ["Formal", "Friendly", "Strict"]) 

if st.button("Generate Response"): 
    if not user_query.strip():
        st.warning("Please enter a customer message first.")
    else:
        with st.spinner("Generating email..."):
            response = generate_email(user_query, tone)
        
        st.success("Generated Successfully!")

        # Show Output
        st.subheader("✉️ Generated Reply")
        st.write(response)
