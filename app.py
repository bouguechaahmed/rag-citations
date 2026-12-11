import streamlit as st

from src.rag import answer

st.set_page_config(page_title="Assistant RAG avec citations")
st.title("Assistant RAG avec citations")
st.caption("Réponses uniquement à partir de 25 articles Wikipédia sur l'intelligence artificielle.")

question = st.text_input("Pose ta question :")

if question:
    with st.spinner("Recherche et rédaction de la réponse..."):
        text, passages = answer(question)

    st.subheader("Réponse")
    st.write(text)

    with st.expander("Passages utilisés"):
        for p in passages:
            st.markdown(f"**{p['source']}**, p.{p['page']} — *{p['section']}*")
            st.text(p['text'])