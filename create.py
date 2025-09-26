import sqlite3 as sq

DB_PATH = 'alunos.db'

def get_connection():
    return sq.connect(DB_PATH)

def criar_tabela():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER NOT NULL,
                email TEXT UNIQUE NOT NULL,
                curso TEXT NOT NULL
            );     
                 ''')

def inserir_aluno(nome, idade, email, curso):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute('INSERT INTO alunos (nome, idade, email, curso) VALUES (?, ?, ?, ?)', (nome, idade, email, curso))
        conn.commit()
        return cur.lastrowid
    
if __name__ == '__main__':
    criar_tabela()
    print("### Bem vindo ao pornoGay ###")
    nome = input("Nome do aluno: ")
    idade = int(input("Idade do aluno: "))
    email = input("Email do aluno: ")
    curso = input("Curso do aluno: ")
   
    novo_id = inserir_aluno(nome, idade, email, curso)

    print(f"Aluno inserido com ID: {novo_id}")