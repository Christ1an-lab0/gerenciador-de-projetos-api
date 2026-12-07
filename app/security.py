from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from app.infra.database.database import get_db, Session
from app import crud
from app.config import settings


pwb_context = PasswordHash.recommended()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login", auto_error=False)
headers_auth = {"WWW-Authenticate": "Bearer"}


def criar_hash_senha(senha: str):
    return pwb_context.hash(senha)


def verificar_senha(sem_hash: str, com_hash: str):
    return pwb_context.verify(sem_hash, com_hash)


def criar_access_token(
    id_usuario, duracao_token=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dict_info = {"sub": str(id_usuario), "exp": data_expiracao, "   ": "access"}
    jwt_codificado = jwt.encode(
        dict_info, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
    return jwt_codificado


def criar_refresh_token(
    id_usuario, duracao_token=timedelta(minutes=settings.REFRESH_TOKEN_EXPIRE_MINUTES)
):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dict_info = {"sub": str(id_usuario), "exp": data_expiracao, "type": "refresh"}
    jwt_codificado = jwt.encode(
        dict_info, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
    return jwt_codificado


def verificar_refresh_token(refresh_token: str):
    try:
        payload = jwt.decode(
            refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        if payload.get("type") != "refresh":
            return None
        user_id = payload.get("sub")
        user_id: str = payload.get("sub")
        if user_id is None:
            return None
        return user_id
    except JWTError:
        return None


def obter_usuario_atual(
    token: str | None = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Necessário login para acessar esse recurso",
            headers=headers_auth,
        )

    try:
        jwt_decodificado = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        usuario_id: str | None = jwt_decodificado.get("sub")

        if jwt_decodificado.get("type") != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Tipo de token inválido",
                headers=headers_auth,
            )

        if usuario_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciais inválidas",
                headers=headers_auth,
            )

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Não foi possível validar as credenciais",
            headers=headers_auth,
        )

    usuario = crud.buscar_usuario_id(usuario_id=int(usuario_id), db=db)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuário não encontrado",
            headers=headers_auth,
        )
    if not usuario.ativo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Usuário desativado"
        )

    return usuario
