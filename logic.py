# ==========================================
# SISTEMA DE GESTAO ACADEMICA SIMPLIFICADO
# Ficheiro: logic.py
# ==========================================

# LINHA 1 - Importar a funcao de ligacao
from database import conectar


# ==========================================
# FUNCAO 1 - ADICIONAR ESTUDANTE
# ==========================================

def adicionar_estudante(numero, nome, curso):

    # Verificar se os campos estao preenchidos
    if not nome or not curso:
        return "Preencha todos os campos!"

    # Verificar se o numero e valido
    try:
        numero = int(numero)
    except (ValueError, TypeError):
        return "O numero do estudante deve ser valido!"

    # Estabelecer ligacao a base de dados
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            "INSERT INTO estudantes (numero, nome, curso) VALUES (?, ?, ?)",
            (numero, nome, curso)
        )

        conexao.commit()
        return "Estudante adicionado com sucesso!"

    except Exception as erro:
        return f"Erro ao adicionar estudante: {erro}"

    finally:
        conexao.close()


# ==========================================
# FUNCAO 2 - LISTAR ESTUDANTES
# ==========================================

def listar_estudantes():

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("SELECT * FROM estudantes")
        estudantes = cursor.fetchall()

        return estudantes

    finally:
        conexao.close()


# ==========================================
# FUNCAO 3 - ADICIONAR UNIDADE CURRICULAR
# ==========================================

def adicionar_unidade_curricular(nome, codigo):

    if not nome or not codigo:
        return "Preencha todos os campos!"

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute(
            "INSERT INTO unidades_curriculares (nome, codigo) VALUES (?, ?)",
            (nome, codigo)
        )

        conexao.commit()
        return "Unidade curricular adicionada com sucesso!"

    except Exception as erro:
        return f"Erro ao adicionar unidade curricular: {erro}"

    finally:
        conexao.close()


# ==========================================
# FUNCAO 4 - LISTAR UNIDADES CURRICULARES
# ==========================================

def listar_unidades_curriculares():

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("SELECT * FROM unidades_curriculares")
        unidades = cursor.fetchall()

        return unidades

    finally:
        conexao.close()


# ==========================================
# FUNCAO 5 - REGISTAR CLASSIFICACAO
# ==========================================

def registar_classificacao(numero_estudante, codigo_uc, nota):

    try:
        numero_estudante = int(numero_estudante)
        nota = float(nota)
    except (ValueError, TypeError):
        return "Introduza valores validos!"

    if nota < 0 or nota > 20:
        return "A classificacao deve estar entre 0 e 20!"

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # Procurar estudante
        cursor.execute(
            "SELECT id FROM estudantes WHERE numero = ?",
            (numero_estudante,)
        )

        estudante = cursor.fetchone()

        if estudante is None:
            return "Estudante nao encontrado!"

        # Procurar unidade curricular
        cursor.execute(
            "SELECT id FROM unidades_curriculares WHERE codigo = ?",
            (codigo_uc,)
        )

        unidade = cursor.fetchone()

        if unidade is None:
            return "Unidade curricular nao encontrada!"

        # Verificar classificacao existente
        cursor.execute(
            "SELECT id FROM classificacoes WHERE estudante_id = ? AND unidade_id = ?",
            (estudante[0], unidade[0])
        )

        if cursor.fetchone() is not None:
            return "Este estudante ja tem classificacao nesta unidade curricular!"

        # Inserir classificacao
        cursor.execute(
            "INSERT INTO classificacoes (estudante_id, unidade_id, nota) VALUES (?, ?, ?)",
            (estudante[0], unidade[0], nota)
        )

        conexao.commit()
        return "Classificacao registada com sucesso!"

    except Exception as erro:
        return f"Erro ao registar classificacao: {erro}"

    finally:
        conexao.close()


# ==========================================
# FUNCAO 6 - CALCULAR MEDIA
# ==========================================

def calcular_media(numero_estudante):

    try:
        numero_estudante = int(numero_estudante)
    except (ValueError, TypeError):
        return None

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        # Procurar estudante
        cursor.execute(
            "SELECT id FROM estudantes WHERE numero = ?",
            (numero_estudante,)
        )

        estudante = cursor.fetchone()

        if estudante is None:
            return None

        # Calcular media das classificacoes
        cursor.execute(
            "SELECT AVG(nota) FROM classificacoes WHERE estudante_id = ?",
            (estudante[0],)
        )

        resultado = cursor.fetchone()

        return resultado[0]

    finally:
        conexao.close()

# ==========================================
# FUNCAO 7 - LISTAR CLASSIFICACOES
# ==========================================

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


