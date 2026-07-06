import streamlit as st
from rag_pipeline import RagSystem

@st.cache_resource
def load_rag():
    return RagSystem()

rag = load_rag()

st.title("Локальный RAG-ассистент Политеха")

query = st.text_input("Введите ваш вопрос:")

if st.button("Спросить") and query:
    with st.spinner('Ищу в документах и генерирую ответ...'):
        answer, context = rag.generate_answer(query)
        st.write("### Ответ:")
        st.write(answer)