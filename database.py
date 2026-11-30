
import sqlite3

def conectar():
    return sqlite3.connect("academico.db")


def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    # Tabela de estudantes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero INTEGER UNIQUE NOT NULL,
            nome TEXT NOT NULL,
            curso TEXT NOT NULL
        )
    """)

    # Tabela de unidades curriculares
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS unidades_curriculares (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            codigo TEXT UNIQUE NOT NULL
        )
    """)

    # Tabela de classificações
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS classificacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estudante_id INTEGER NOT NULL,
            unidade_id INTEGER NOT NULL,
            nota REAL NOT NULL CHECK(nota >= 0 AND nota <= 20),
            FOREIGN KEY (estudante_id) REFERENCES estudantes(id),
            FOREIGN KEY (unidade_id) REFERENCES unidades_curriculares(id)
        )
    """)

    conexao.commit()
    conexao.close()


if __name__ == "__main__":
    criar_tabelas()
    print("Base de dados criada com sucesso!")
    




