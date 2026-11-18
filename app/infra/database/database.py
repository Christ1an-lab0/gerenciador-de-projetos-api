from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "sqlite:///banco.db"
engine = create_engine(db_url, connect_args={"check_same_thread": False})
#(Nota técnica: esse connect_args={"check_same_thread": False} é uma exigência específica do SQLite quando o usamos com FastAPI para evitar conflitos de threads).
Session = sessionmaker(autocommit=False,autoflush=False,bind=engine)
#Em resumo: essa linha cria o molde padrão que usaremos para abrir sessões seguras e controladas em cada rota da nossa API.

def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
