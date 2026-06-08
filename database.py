import sqlite3

def conectar_banco():
    conexao = sqlite3.connect('banco.db')
    cursor = conexao.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS contas_bancarias(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        titular TEXT NOT NULL,
        saldo FLOAT NOT NULL,
        cpf TEXT NOT NULL UNIQUE)""")

    cursor.execute("""CREATE TABLE IF NOT EXISTS historico_transacoes(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        conta_id INTEGER NOT NULL,
        tipo TEXT NOT NULL,
        valor FLOAT NOT NULL,
        data_hora TEXT NOT NULL,
        FOREIGN KEY(conta_id) REFERENCES contas_bancarias(id))
        """)
    conexao.commit()
    return conexao
