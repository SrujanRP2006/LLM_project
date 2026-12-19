import streamlit as st
import groq as Groq

st.set_page_config(page_title = "myapp_llm", layout  = "centered")

st.title("AI Interview Assistant")

st.caption("Lanched by Srujan RP")

st.caption("This application generates Questions and answers for interviews")

role = st.selectbox("job role" , ["python Developer" , "ML Developer" , "Data Analyst" , "Software Engineer" , "DevOps Engineer" , "Network Engineer" ] )

role = st.selectbox("Difficulty" , ["Trainee","Biggenner","Intermediate","Advanced"])
