from decimal import Decimal, InvalidOperation

from models.produto import Produto


class ProdutoFactory:
    @staticmethod
    def dados_iniciais():
        return [
            {
                "nome": "Notebook Gamer",
                "categoria": "Informática",
                "descricao": "Notebook para jogos e produtividade.",
                "preco": Decimal("4599.90"),
            },
            {
                "nome": "Fone Bluetooth",
                "categoria": "Áudio",
                "descricao": "Fone sem fio com autonomia de longa duração.",
                "preco": Decimal("219.90"),
            },
            {
                "nome": "Cadeira Ergonômica",
                "categoria": "Móveis",
                "descricao": "Cadeira ideal para escritório e estudo.",
                "preco": Decimal("1299.00"),
            },
            {
                "nome": "Teclado Mecânico",
                "categoria": "Periféricos",
                "descricao": "Teclado com switches táteis e iluminação RGB.",
                "preco": Decimal("389.90"),
            },
            {
                "nome": "Monitor 27\"",
                "categoria": "Informática",
                "descricao": "Monitor Full HD com alta taxa de atualização.",
                "preco": Decimal("1099.00"),
            },
            {
                "nome": "Smartwatch Fit",
                "categoria": "Wearables",
                "descricao": "Relógio inteligente com monitoramento de saúde.",
                "preco": Decimal("699.90"),
            },
            {
                "nome": "Caixa de Som Bluetooth",
                "categoria": "Áudio",
                "descricao": "Caixa portátil com som potente e bateria duradoura.",
                "preco": Decimal("249.90"),
            },
            {
                "nome": "Mesa para Escritório",
                "categoria": "Móveis",
                "descricao": "Mesa compacta para home office e estudo.",
                "preco": Decimal("849.90"),
            },
        ]

    @staticmethod
    def criar_ou_atualizar(form, produto=None):
        nome = form.get("nome", "").strip()
        categoria = form.get("categoria", "").strip()
        descricao = form.get("descricao", "").strip()
        preco_raw = form.get("preco", "").strip().replace(",", ".")

        errors = []

        if not nome:
            errors.append("O nome é obrigatório.")
        if not categoria:
            errors.append("A categoria é obrigatória.")
        if not descricao:
            errors.append("A descrição é obrigatória.")

        try:
            preco = Decimal(preco_raw)
            if preco < 0:
                raise InvalidOperation
        except (InvalidOperation, ValueError):
            errors.append("Informe um preço válido.")
            preco = None

        if errors:
            return produto, errors

        if produto is None:
            produto = Produto()

        produto.nome = nome
        produto.categoria = categoria
        produto.descricao = descricao
        produto.preco = preco

        return produto, []