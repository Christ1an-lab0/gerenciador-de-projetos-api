from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routes import projeto, usuario
from app.infra.database.database import engine, Session  # Importe sua engine de conexão
from app.infra.database.models import Base

# esse app que instancia o FastAPI é o nome "app" do uvicorn
from app.infra.database.init_db import criar_admin_padrao


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = Session()
    try:
        criar_admin_padrao(db)
    finally:
        db.close()

    yield


app = FastAPI(lifespan=lifespan)

Base.metadata.create_all(bind=engine)


@app.get("/")
def boas_vindas():
    return {"mensagem": "Bem vindo, Navegante!"}


app.include_router(usuario.router)
app.include_router(projeto.router)
