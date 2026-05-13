from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from application.use_cases import CriarProduto, ListarProdutos, AplicarDesconto
from infrastructure.memory_repo import MemoryProdutoRepository

app = FastAPI(title="Clean Architecture — FastAPI")
repo = MemoryProdutoRepository()

class ProdutoIn(BaseModel):
    nome: str; preco: float; estoque: int

class DescontoIn(BaseModel):
    desconto_pct: float

@app.post("/produtos", status_code=201, tags=["Produtos"])
def criar(data: ProdutoIn):
    return vars(CriarProduto(repo).execute(**data.model_dump()))

@app.get("/produtos", tags=["Produtos"])
def listar():
    return [vars(p) for p in ListarProdutos(repo).execute()]

@app.post("/produtos/{id}/desconto", tags=["Produtos"])
def desconto(id: int, data: DescontoIn):
    try:
        preco = AplicarDesconto(repo).execute(id, data.desconto_pct)
        return {"preco_com_desconto": preco}
    except (LookupError, ValueError) as e:
        raise HTTPException(400, str(e))
