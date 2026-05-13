from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int
    id: int | None = None
    criado_em: datetime = field(default_factory=datetime.utcnow)

    def aplicar_desconto(self, pct: float) -> float:
        if not 0 < pct < 100: raise ValueError("Desconto deve ser entre 0 e 100%")
        return self.preco * (1 - pct/100)

    def tem_estoque(self) -> bool:
        return self.estoque > 0
