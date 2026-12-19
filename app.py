import streamlit as st
import groq as Groq

st.set_page_config(page_title = "myapp_llm", layout  = "centered")

st.title("AI Interview Assistant")

st.caption("Lanched by Srujan RP")

st.caption("This application generates Questions and answers for interviews")

role = st.selectbox("job role" , ["python Developer" , "ML Developer" , "Data Analyst" , "Software Engineer" , "DevOps Engineer" , "Network Engineer" ] )

role = st.selectbox("Difficulty" , ["Trainee","Biggenner","Intermediate","Advanced"])

model = st.selectbox("Model" , ["gpt-oss-20b" , "gpt-oss-120b" , "qwen/qwen3.8-27b"])

key = st.secrets['GROQ_API_KEY']
