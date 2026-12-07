from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import settings

engine = create_engine(settings.DATABASE_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Em resumo: essa linha cria o molde padrão que usaremos para abrir sessões seguras e controladas em cada rota da nossa API.


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()
