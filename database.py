import sqlite3

DATABASE = 'database.db'

def conectar():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    # Tabela de Alunos com coluna avatar incluída
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS alunos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        nivel INTEGER,
        xp INTEGER,
        moedas INTEGER,
        sequencia INTEGER,
        avatar TEXT
    )
    ''')

    # Tabela de Badges
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS badges (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        raridade TEXT,
        aluno_id INTEGER
    )
    ''')

    # Tabela de Missões
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS missoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        xp INTEGER,
        status TEXT,
        aluno_id INTEGER
    )
    ''')

    # Tabela de Inventário (Itens comprados)
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS inventario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_nome TEXT,
        aluno_id INTEGER
    )
    ''')

    # Inserir dados de teste caso o banco esteja limpo
    cursor.execute("SELECT COUNT(*) FROM alunos")
    if cursor.fetchone()[0] == 0:
        # Define uma URL de imagem direta do GitHub como avatar inicial estável
        avatar_inicial = "https://githubusercontent.com"
        cursor.execute("INSERT INTO alunos (nome, nivel, xp, moedas, sequencia, avatar) VALUES ('João Pedro', 6, 1980, 350, 7, ?)", (avatar_inicial,))
        
        # Badges reais iniciais
        cursor.execute("INSERT INTO badges (titulo, raridade, aluno_id) VALUES ('Primeiro Passo Digital', 'Comum', 1)")
        cursor.execute("INSERT INTO badges (titulo, raridade, aluno_id) VALUES ('Mestre do Conteúdo', 'Raro', 1)")
        cursor.execute("INSERT INTO badges (titulo, raridade, aluno_id) VALUES ('Excelência Acadêmica', 'Épico', 1)")
        
        # Missões reais iniciais
        cursor.execute("INSERT INTO missoes (titulo, xp, status, aluno_id) VALUES ('Completar 1 aula hoje', 50, 'Pendente', 1)")
        cursor.execute("INSERT INTO missoes (titulo, xp, status, aluno_id) VALUES ('Participar do Hub Gamer', 100, 'Concluída', 1)")

    conn.commit()
    conn.close()
