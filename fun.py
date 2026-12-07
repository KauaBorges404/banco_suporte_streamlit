
import streamlit as st
import piloto.banco as banco

st.title("Chamado de Suporte")
st.write("Cadastro de Chamados")

with st.form("Cadastro", clear_on_submit=True):
    nome = st.text_input(
        "Nome",
        placeholder="Nome do Funcionário"
    )

    setor = st.selectbox(
        "Setor",
        ["TI", "RH", "Financeiro", "Marketing"]
    )

    descricao = st.text_area(
        "Descrição",
        placeholder="Descreva o problema"
    )

    enviar = st.form_submit_button("Enviar")

# Verificação de erro
if enviar:
    if nome.strip() == "" or descricao.strip() == "":
        st.warning("Todos os campos são obrigatórios.")
    else:
        resultado = banco.cadastrar_chamado(
            nome, setor, descricao
        )

        if resultado:
            st.success("Chamado enviado com sucesso!")
        else:
            st.error("Erro ao enviar chamado.")
