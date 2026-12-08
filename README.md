# Sistema de Suporte TI

Projeto desenvolvido como atividade prática utilizando Python, Streamlit e MySQL.

## Tecnologias utilizadas
- Python
- Streamlit
- MySQL
- MySQL Connector
- Pandas

## Funcionalidades
- Cadastro de chamados de suporte.
- Cadastro de técnicos.
- Definição de nível dos técnicos (Junior, Pleno e Senior).
- Integração com banco de dados MySQL.
- Controle de permissões de usuários.

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/KauaBorges404/banco_suporte_streamlit.git
```

2. Instale as dependências:

```bash
pip install streamlit mysql-connector-python pandas
```

3. Configure o banco de dados MySQL utilizando o arquivo `banco_suporte01.sql`.

4. Configure a conexão com o banco de dados no arquivo `piloto/banco.py`.

5. Execute o sistema:

```bash
python -m streamlit run fun.py
```

Para executar o cadastro de técnicos:

```bash
python -m streamlit run tec.py
```

## Objetivo

Praticar a integração entre Python e MySQL, criação de interfaces com Streamlit e gerenciamento de permissões de usuários.

## Autor

Kauã Borges
