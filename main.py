import sqlite3

try:
    # Conectar ao banco
    con = sqlite3.connect("prototutoria.db")
    cur = con.cursor()

    # Criar tabela
    cur.execute("""
    CREATE TABLE IF NOT EXISTS professores (
        id INTEGER PRIMARY KEY,
        matricula TEXT NOT NULL,
        nome TEXT NOT NULL,
        disciplina TEXT NOT NULL
    );
    """)

    # Inserções
    dados = [
        (1, "MT100", "Carlos Silva", "Matemática"),
        (2, "LP200", "Daniela Rocha", "Língua Portuguesa"),
        (3, "FIS300", "João Lima", "Física")
    ]

    cur.executemany(
        "INSERT OR IGNORE INTO professores (id, matricula, nome, disciplina) VALUES (?, ?, ?, ?);",
        dados
    )

    con.commit()
    print("Tudo funcionou! Banco criado e dados inseridos.")

except Exception as e:
    print("Erro:", e)

finally:
    con.close()
