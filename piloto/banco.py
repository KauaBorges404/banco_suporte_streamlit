
import mysql.connector
import pandas as pd

# Conexão com MySQL
def conectar(usuario, senha):
    conexao = mysql.connector.connect(
        host="localhost",
        user=usuario,
        password=senha,
        database="suporte_ti"
    )
    return conexao


# Cadastro de chamados
def cadastrar_chamado(nome, setor, descricao):
    conexao = conectar("funcionario", "Fun@2026")
    cursor = conexao.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO chamado (nome_fun, setor, descricao)
            VALUES (%s, %s, %s)
            """,
            (nome, setor, descricao)
        )

        conexao.commit()
        return True

    except mysql.connector.Error as erro:
        print("Erro:", erro)
        conexao.rollback()
        return False

    finally:
        cursor.close()
        conexao.close()


# Cadastro de técnicos
def cadastrar_tecnico(nome, nivel):
    conexao = conectar("root", "root")
    cursor = conexao.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO tecnicos (nome, nivel)
            VALUES (%s, %s)
            """,
            (nome, nivel)
        )

        conexao.commit()
        return True

    except mysql.connector.Error as erro:
        print("Erro:", erro)
        conexao.rollback()
        return False

    finally:
        cursor.close()
        conexao.close()

