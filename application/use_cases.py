from domain.entities import Produto
from domain.repositories import ProdutoRepository

class CriarProduto:
    def __init__(self, repo: ProdutoRepository): self.repo = repo
    def execute(self, nome: str, preco: float, estoque: int) -> Produto:
        if preco < 0: raise ValueError("Preço não pode ser negativo")
        return self.repo.salvar(Produto(nome=nome, preco=preco, estoque=estoque))

class ListarProdutos:
    def __init__(self, repo: ProdutoRepository): self.repo = repo
    def execute(self) -> list[Produto]: return self.repo.listar()

class AplicarDesconto:
    def __init__(self, repo: ProdutoRepository): self.repo = repo
    def execute(self, id: int, desconto: float) -> float:
        produto = self.repo.buscar_por_id(id)
        if not produto: raise LookupError(f"Produto {id} não encontrado")
        return produto.aplicar_desconto(desconto)
