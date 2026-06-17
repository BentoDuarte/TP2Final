from flask import Blueprint, flash, redirect, render_template, request, url_for

from factories.produto_factory import ProdutoFactory
from repositories.produto_repository import ProdutoRepository
from extensions import db


produto_bp = Blueprint("produto", __name__)


@produto_bp.route("/produtos")
def lista_produtos():
    busca = request.args.get("busca", "").strip()
    page = request.args.get("page", 1, type=int)
    produtos = ProdutoRepository.listar_produtos(busca=busca, page=page)
    return render_template("produtos.html", produtos=produtos, busca=busca)


@produto_bp.route("/produtos/novo", methods=["GET", "POST"])
def novo_produto():
    if request.method == "POST":
        produto, erros = ProdutoFactory.criar_ou_atualizar(request.form)
        if erros:
            for erro in erros:
                flash(erro, "danger")
            return render_template("novo_produto.html", produto=produto, titulo="Novo produto", acao="Criar")

        db.session.add(produto)
        db.session.commit()
        flash("Produto cadastrado com sucesso.", "success")
        return redirect(url_for("produto.lista_produtos"))

    return render_template("novo_produto.html", produto=None, titulo="Novo produto", acao="Criar")


@produto_bp.route("/produtos/<int:produto_id>/editar", methods=["GET", "POST"])
def editar_produto(produto_id):
    produto = ProdutoRepository.buscar_por_id(produto_id)

    if request.method == "POST":
        produto, erros = ProdutoFactory.criar_ou_atualizar(request.form, produto)
        if erros:
            for erro in erros:
                flash(erro, "danger")
            return render_template("novo_produto.html", produto=produto, titulo="Editar produto", acao="Salvar")

        db.session.commit()
        flash("Produto atualizado com sucesso.", "success")
        return redirect(url_for("produto.lista_produtos"))

    return render_template("novo_produto.html", produto=produto, titulo="Editar produto", acao="Salvar")


@produto_bp.route("/produtos/<int:produto_id>/excluir", methods=["POST"])
def excluir_produto(produto_id):
    produto = ProdutoRepository.buscar_por_id(produto_id)
    ProdutoRepository.remover(produto)
    flash("Produto excluído com sucesso.", "success")
    return redirect(url_for("produto.lista_produtos"))