# FastAPI App

Uma API moderna, assíncrona e bem estruturada construída com **FastAPI** + **SQLAlchemy** usando **jj** (Jujutsu VCS).

---

## 🚀 Como Executar

```powershell
uv sync                  # Instalar dependências
uv run uvicorn app.main:app --reload --port 8000
```
A API estará disponível em: http://127.0.0.1:8000

Documentação interativa: http://127.0.0.1:8000/docs

✅ Funcionalidades

CRUD completo de itens

Banco SQLite com SQLAlchemy 2.0

Validação com Pydantic v2

Estrutura modular e escalável

Commits assinados com YubiKey (Verified)

📁 Estrutura

```powershell
app/
├── main.py
├── core/          # config + database
├── models/        # SQLAlchemy
├── schemas/       # Pydantic
└── routers/       # Endpoints
```
🛠 Tecnologias

FastAPI

SQLAlchemy + aiosqlite

uv (project manager)

jj (Jujutsu) + YubiKey SSH signing

Desenvolvido com ❤️ e jj

