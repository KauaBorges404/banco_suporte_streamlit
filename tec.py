import streamlit as st
import piloto.banco as banco

st.title("Técnicos")
st.write("Cadastro de técnicos")

with st.form("Cadastro", clear_on_submit=True):
    nome = st.text_input(
        "Nome",
        placeholder="Nome do Técnico"
    )

    nivel = st.selectbox(
        "Nível",
        ["Junior", "Pleno", "Senior"]
    )

    enviar = st.form_submit_button("Cadastrar")

# Verificação de erro
if enviar:
    if nome.strip() == "":
        st.warning("O nome é obrigatório.")
    else:
        resultado = banco.cadastrar_tecnico(nome, nivel)

        if resultado:
            st.success("Técnico cadastrado com sucesso!")
        else:
            st.error("Não foi possível cadastrar o técnico.")