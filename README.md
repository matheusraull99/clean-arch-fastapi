# Clean Architecture — FastAPI

> 🔴 Sênior — CRUD de produtos seguindo Clean Architecture: Domain, Application, Infrastructure, Interface

## Diagrama

```mermaid
flowchart TD
    A([HTTP Request]) --> B[Interface: FastAPI Router]
    B --> C[Application: Use Cases]
    C --> D[Domain: Entities + Rules]
    C --> E[Domain: Repository interface]
    E --> F[Infrastructure: MemoryRepo]
    F --> G[(In-memory store)]
    D --> H{Regras de negócio}
    H --> C
```

## Tecnologias

- Python 3.11+
- FastAPI
- Pydantic v2
- Clean Architecture (Uncle Bob)

## Como usar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
# Docs: http://localhost:8000/docs
```

## Estrutura

```
clean-arch-fastapi/
├── domain/
│   ├── entities.py
│   └── repositories.py
├── application/
│   └── use_cases.py
├── infrastructure/
│   └── memory_repo.py
├── interface/
│   └── api.py
└── main.py
```
