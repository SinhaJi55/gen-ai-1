from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",   # you can replace with any HF model
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_ACCESS_TOKEN")
)
#to run this type streamlit run promts.py
# Wrap with LangChain Chat interface
model = ChatHuggingFace(llm=llm)

st.header('Cricket Information')
user =st.text_input('Enter your Query')
if st.button('Output'): #when clicked on button
    result=model.invoke(user)
    st.write(result.content)#output

 