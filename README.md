A vontade de Aprender não Para!!!
Neste código é apresentado um simples banco de dados utizando o Poetry e o Streamlist
que por sinal fiquei fascinado com a simpliscidade de como usar estas bibliotecas no python.
Aguardo ajuda de vocês, caros colegas, para melhorar este código.

# Projeto banco de dados

Exemplo de CRUD com SQLAlchemy 2 e SQLite.

## Instalação e uso

```bash
poetry install
poetry run python script.py
```

Para usar outro banco, defina `DATABASE_URL` antes de importar ou executar o módulo:

```bash
DATABASE_URL=sqlite:///dados.db poetry run python script.py
```

## Testes

```bash
poetry run python -m unittest discover -s tests -v
```
