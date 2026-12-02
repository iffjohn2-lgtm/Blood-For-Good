from database.conection import conectar

def cadastrar_hemocentro(nome, local):
    conexao = conectar()
    cursor = conexao.cursor()

    comando = """
        INSERT INTO tb_hemocentro VALUES (NULL, %s, %s)
    """

    cursor.execute(comando, (nome, local))
    conexao.commit()

    cursor.close()
    conexao.close()