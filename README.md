# Catálogo de Produtos

Sistema web em Flask para cadastro e gerenciamento de produtos. O projeto permite criar, editar, excluir, listar, buscar e paginar produtos em uma interface responsiva com Bootstrap.

## Tecnologias utilizadas

- Python
- Flask
- Flask-SQLAlchemy
- HTML / CSS
- Bootstrap 5

## Funcionalidades

- cadastro de produtos
- edição de produtos
- exclusão de produtos
- listagem de produtos
- busca por nome, categoria ou descrição
- paginação dos resultados
- campo extra de categoria e descrição para enriquecimento do catálogo

## Estrutura do projeto

- `app.py`
- `models/produto.py`
- `controllers/produto_controller.py`
- `repositories/produto_repository.py`
- `factories/produto_factory.py`
- `templates/base.html`
- `templates/produtos.html`
- `templates/novo_produto.html`
- `static/css/style.css`

## Como executar

1. Crie e ative um ambiente virtual.
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Execute a aplicação:

```bash
python app.py
```

4. Abra no navegador:

```bash
http://localhost:5000
```

O banco SQLite `catalogo.db` será criado automaticamente na primeira execução.

## Publicação no GitHub

Depois de validar o projeto, publique com:

```bash
git add .
git commit -m "Versão final do projeto"
git push origin main
```