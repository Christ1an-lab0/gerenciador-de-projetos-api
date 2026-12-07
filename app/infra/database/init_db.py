from sqlalchemy.orm import Session
from app.infra.database.models import UsuarioModel
from app import security


def criar_admin_padrao(db: Session):
    admin_email = "admin@primeiro.com"
    admin_existente = (
        db.query(UsuarioModel).filter(UsuarioModel.email == admin_email).first()
    )

    if not admin_existente:
        senha_criptograda = security.criar_hash_senha("eusouoprimeiroadmin")

        primeiro_admin = UsuarioModel(
            email=admin_email,
            nome="Primeiro",
            sobrenome="Admin",
            senha=senha_criptograda,
            admin=True,
        )

        db.add(primeiro_admin)
        db.commit()
        db.refresh(primeiro_admin)
        print("admin criado com sucesso")
    else:
        print("> Administrador padrão já existe no banco.")
