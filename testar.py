import sqlite3

con = sqlite3.connect("prototutoria.db")
cur = con.cursor()

cur.execute("SELECT * FROM professores;")
dados = cur.fetchall()

print("Dados encontrados no banco:")
for linha in dados:
    print(linha)

con.close()
