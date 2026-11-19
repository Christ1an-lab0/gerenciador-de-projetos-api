from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from app import crud
from app import schemas
from app.infra.database.database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from app import security
from app.infra.database import models

router = APIRouter(tags=["Usuários"])

@router.post("/login")
def usuario_login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    tem_cadastro = crud.buscar_usuario(email=form_data.username, db=db)

    if not tem_cadastro or not security.verificar_senha(sem_hash=form_data.password, com_hash=tem_cadastro.senha):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos",
            headers=security.headers_auth
        )
    refresh_token = security.criar_refresh_token(id_usuario=tem_cadastro.id)
    access_token = security.criar_access_token(id_usuario=tem_cadastro.id)
    return { "access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"
    }

@router.post("/criar_usuario", response_model=schemas.UsuarioResponse)
def criar_usuario(novo_usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    tem_cadastro = crud.buscar_usuario(email=novo_usuario.email, db=db)

    if tem_cadastro:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Usuario já cadastrado no sistema")
    
    return crud.criar_usuario(db=db, novo_usuario=novo_usuario)

# Corrigido para responder em /usuarios/ evitando duplicidade (/usuarios/usuarios/)
@router.get("/usuarios", response_model=list[schemas.UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return crud.listar_usuarios(db=db) 

@router.post("/refresh")
def requisicao_refresh(refresh: schemas.RequsicaoRefresh, db: Session = Depends(get_db)):
    usuario_id = security.verificar_refresh_token(refresh.refresh_token)
    
    if not usuario_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Token inválido ou expirado",
            headers=security.headers_auth
        )

    novo_access_token = security.criar_access_token(id_usuario=usuario_id)
    
    return {
        "access_token": novo_access_token,
        "token_type": "bearer"
    }

@router.delete("/usuario/{usuario_id}", response_model=schemas.MensagemResponse)
def deletar_usuario(usuario_id: int, usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual), db: Session = Depends(get_db)):
    resultado = crud.deletar_usuario(usuario_id=usuario_id, usuario_atual=usuario_atual, db=db)

    if resultado == "nao_encontrado":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario não existe no sistema")
    if resultado == "não_autorizado":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Você não tem permissão para deletar esse usuario")

    return {"mensagem": "Usuario deletado com sucesso"}
        
@router.patch("/{usuario_id}/admin")
def atualizar_status_admin(
    usuario_id: int, 
    definir_admin: schemas.UsuarioUpdate, 
    usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual),
    db: Session = Depends(get_db)
):
    resultado = crud.definir_usuario_como_admin(usuario_id=usuario_id, definir_admin=definir_admin, usuario_atual=usuario_atual, db=db)

    if resultado == "auto_modificacao":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Você não pode modificar seu proprio status administrador")
    
    if resultado == "nao_autorizado":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Apenas administradores podem definir novos administradores")
    
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario não encontrado")
    
    return {
        "mensagem": "Status de administrador atualizado com sucesso!",
        "usuario_id": resultado.id,
        "admin": resultado.admin
    }
