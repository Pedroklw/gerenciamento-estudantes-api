📚 Sobre o Projeto

Este projeto consiste em uma API REST desenvolvida com FastAPI, SQLAlchemy e PostgreSQL para gerenciamento de estudantes e matrículas.

A aplicação permite realizar operações de cadastro, consulta e remoção de estudantes, além de gerenciar suas matrículas em disciplinas.

O objetivo do projeto é praticar conceitos de desenvolvimento de APIs utilizando Python, banco de dados relacional e arquitetura baseada em modelos e schemas.

🚀 Tecnologias Utilizadas
Python 3.12
FastAPI
SQLAlchemy
PostgreSQL
Pydantic
Uvicorn
📁 Estrutura do Projeto
.
├── database.py
├── main.py
├── models.py
├── schemas.py
└── README.md
Arquivos
database.py: Configuração da conexão com o banco de dados.
models.py: Definição das tabelas do banco utilizando SQLAlchemy.
schemas.py: Validação de dados utilizando Pydantic.
main.py: Rotas e lógica principal da API.
⚙️ Funcionalidades
Estudantes
Criar estudante
Listar todos os estudantes
Buscar estudante por ID
Remover estudante
Matrículas
Criar matrícula
Listar matrículas
🗄️ Banco de Dados

O projeto utiliza PostgreSQL para armazenamento dos dados.

Exemplo de conexão:

DATABASE_URL = "postgresql://usuario:senha@localhost/escola"
▶️ Como Executar
1. Clone o repositório
git clone https://github.com/seu-usuario/api-escola-fastapi.git
2. Acesse a pasta do projeto
cd api-escola-fastapi
3. Crie um ambiente virtual
python -m venv venv
4. Ative o ambiente virtual

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate
5. Instale as dependências
pip install -r requirements.txt
6. Execute a aplicação
uvicorn main:app --reload
📖 Documentação da API

Após iniciar o servidor, acesse:

Swagger UI:

http://127.0.0.1:8000/docs

Redoc:

http://127.0.0.1:8000/redoc
🎯 Objetivo Acadêmico

Este projeto foi desenvolvido para fins de estudo e prática de desenvolvimento de APIs REST com FastAPI, integração com PostgreSQL e utilização do SQLAlchemy para manipulação de dados.

👨‍💻 Autor

Pedro Watanabe
