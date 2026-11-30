from logic import adicionar_unidade_curricular, registar_classificacao, calcular_media

print(adicionar_unidade_curricular("Bases de Dados", "TPSI02"))

print(registar_classificacao(1001, "TPSI02", 14))

print("Media:", calcular_media(1001))

def listar_classificacoes():
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT
                estudantes.numero,
                estudantes.nome,
                unidades_curriculares.codigo,
                unidades_curriculares.nome,
                classificacoes.nota
            FROM classificacoes
            INNER JOIN estudantes
                ON classificacoes.estudante_id = estudantes.id
            INNER JOIN unidades_curriculares
                ON classificacoes.unidade_id = unidades_curriculares.id
            ORDER BY estudantes.nome, unidades_curriculares.nome
        """)

        return cursor.fetchall()

    finally:
        conexao.close()
