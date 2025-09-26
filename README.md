# 📚 Sistema de Cadastro de Alunos (Python + SQLite)

Um projeto simples e didático em **Python** com banco de dados **SQLite** para cadastrar alunos diretamente pelo terminal.  
Ideal para quem está aprendendo sobre **bancos de dados**, **persistência de informações** e **programação com Python**. 🚀

---

## 🧠 Sobre o Projeto

Este sistema permite criar e gerenciar um banco de dados de alunos de forma rápida e simples.  
Ao executar o programa, ele cria automaticamente a tabela no banco (se não existir) e solicita as informações do aluno para armazená-las.

---

## ✨ Funcionalidades

- 🗄️ Criação automática do banco de dados `alunos.db`  
- 📁 Criação da tabela `alunos` (se não existir)  
- 🧑‍🎓 Cadastro de alunos com os seguintes dados:
  - Nome
  - Idade
  - Email (único)
  - Curso
- 📌 Exibição do **ID** gerado para o novo aluno cadastrado

---

## 🛠️ Tecnologias Utilizadas

- 🐍 **Python 3**
- 🗃️ **SQLite3** (banco de dados embutido no Python)
- 💻 Terminal (CLI) para entrada de dados

---

## Codigo

```python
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
    print("### Bem-vindo ao Sistema de Cadastro de Alunos ###")
    nome = input("Nome do aluno: ")
    idade = int(input("Idade do aluno: "))
    email = input("Email do aluno: ")
    curso = input("Curso do aluno: ")
   
    novo_id = inserir_aluno(nome, idade, email, curso)
    print(f"✅ Aluno inserido com ID: {novo_id}")

## 📂 Estrutura do Projeto

