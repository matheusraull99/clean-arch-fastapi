from domain.entities import Produto
from domain.repositories import ProdutoRepository

class MemoryProdutoRepository(ProdutoRepository):
    def __init__(self):
        self._store: dict[int, Produto] = {}
        self._next_id = 1

    def salvar(self, produto: Produto) -> Produto:
        if produto.id is None:
            produto.id = self._next_id; self._next_id += 1
        self._store[produto.id] = produto
        return produto

    def buscar_por_id(self, id: int) -> Produto | None:
        return self._store.get(id)

    def listar(self) -> list[Produto]:
        return list(self._store.values())

    def deletar(self, id: int) -> bool:
        if id in self._store: del self._store[id]; return True
        return False
