from flask import Flask, redirect, url_for

from extensions import db


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "catalogo-produtos-final"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///catalogo.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from controllers.produto_controller import produto_bp
    from models.produto import Produto
    from factories.produto_factory import ProdutoFactory

    app.register_blueprint(produto_bp)

    @app.route("/")
    def index():
        return redirect(url_for("produto.lista_produtos"))

    with app.app_context():
        db.create_all()
        produtos_existentes = {produto.nome for produto in Produto.query.all()}
        for dados in ProdutoFactory.dados_iniciais():
            if dados["nome"] not in produtos_existentes:
                db.session.add(Produto(**dados))
            db.session.commit()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)