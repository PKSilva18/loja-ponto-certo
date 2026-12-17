# Loja Ponto Certo

Sistema de cadastro e controle de produtos com interface web e módulos Python para integração com MySQL.

## Conteúdo

- `frontend/`: telas de login, recuperação de senha e gerenciamento de produtos.
- `autentica_mysql.py`: operações de autenticação e recuperação de senha.
- `banco.py`: conexão MySQL configurada por variáveis de ambiente.
- `categoria.py`, `produto.py`, `repositorio_mysql.py` e `estoque_service.py`: módulos de domínio e acesso a dados.

## Estado do projeto

Este repositório contém os arquivos recebidos. O servidor da API chamado pelo frontend e o esquema SQL do banco não estão incluídos; portanto, o projeto ainda não pode ser executado ou publicado como aplicação web apenas com estes arquivos.

Não publique credenciais reais. Configure a conexão MySQL usando `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD` e `MYSQL_DATABASE` no ambiente.
