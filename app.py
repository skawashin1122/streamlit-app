import streamlit as st

st.title("Streamlit TODO App")

task = st.text_input("タスクを入力してください")
st.button("追加")
