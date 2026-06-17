from extensions import db
from models.produto import Produto
from sqlalchemy import or_


class ProdutoRepository:
    @staticmethod
    def listar_produtos(busca=None, page=1, per_page=6):
        query = Produto.query.order_by(Produto.id.desc())

        if busca:
            filtro = f"%{busca}%"
            query = query.filter(
                or_(
                    Produto.nome.ilike(filtro),
                    Produto.categoria.ilike(filtro),
                    Produto.descricao.ilike(filtro),
                )
            )

        return query.paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def buscar_por_id(produto_id):
        return Produto.query.get_or_404(produto_id)

    @staticmethod
    def salvar():
        db.session.commit()

    @staticmethod
    def remover(produto):
        db.session.delete(produto)
        db.session.commit()