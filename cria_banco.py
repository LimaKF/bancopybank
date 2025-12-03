import sqlite3

# Conecta (ou cria) o arquivo banco.db
connection = sqlite3.connect('banco.db')
cursor = connection.cursor()

# Cria tabela de Usuários
cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        saldo REAL NOT NULL
    )
''')

# Cria tabela de Transações
cursor.execute('''
    CREATE TABLE IF NOT EXISTS transacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        data TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES usuarios(id)
    )
''')

# Cria o usuário ADMIN padrão (se não existir)
try:
    cursor.execute("INSERT INTO usuarios (username, password, saldo) VALUES (?, ?, ?)", 
                   ('admin', 'admin', 10000.00))
    print("Usuário Admin criado com sucesso!")
except sqlite3.IntegrityError:
    print("Usuário Admin já existe.")

connection.commit()
connection.close()
print("Banco de dados configurado com sucesso!")