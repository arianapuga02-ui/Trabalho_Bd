import sqlite3

def criar_conexao():
    return sqlite3.connect("prototutoria.db")

def criar_tabela(con):
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS professores (
            id INTEGER PRIMARY KEY,
            matricula TEXT NOT NULL,
            nome TEXT NOT NULL,
            disciplina TEXT NOT NULL
        );
    """)
    con.commit()

def inserir_dados(con):
    cur = con.cursor()
    dados = [
        (1, "MT100", "Carlos Silva", "Matemática"),
        (2, "LP200", "Daniela Rocha", "Língua Portuguesa"),
        (3, "FIS300", "João Lima", "Física"),
        (4, "QUI400", "Marina Costa", "Química"),
        (5, "HIS500", "Pedro Alves", "História")
    ]
    cur.executemany("""
        INSERT OR IGNORE INTO professores (id, matricula, nome, disciplina) 
        VALUES (?, ?, ?, ?);
    """, dados)
    con.commit()

def listar_dados(con):
    cur = con.cursor()
    cur.execute("SELECT * FROM professores;")
    dados = cur.fetchall()
    print("Dados encontrados no banco:")
    for linha in dados:
        print(linha)

def main():
    con = criar_conexao()
    criar_tabela(con)
    inserir_dados(con)
    listar_dados(con)
    con.close()

if __name__ == "__main__":
    main()
