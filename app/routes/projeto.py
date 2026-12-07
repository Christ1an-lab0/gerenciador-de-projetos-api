from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status
from app import schemas
from app import crud
from app.infra.database.database import get_db
from app.infra.database import models
from app import security

# Ajustado o prefixo para /projetos para padronizar as URLs
router = APIRouter(
    prefix="/projetos",
    tags=["Projetos"],
    dependencies=[Depends(security.obter_usuario_atual)],
)


@router.post("/", response_model=schemas.ProjetoResponse)
def criar_novo_projeto(
    projeto: schemas.ProjetoSchema,
    db: Session = Depends(get_db),
    usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual),
):
    if not usuario_atual.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Apenas administradores podem criar novos projetos.",
        )

    return crud.criar_projeto(db=db, projeto=projeto)


@router.patch("/{projeto_id}/cancelar", response_model=schemas.ProjetoResponse)
def cancelar_projeto(
    projeto_id: int,
    db: Session = Depends(get_db),
    usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual),
):
    resultado = crud.cancelar_projeto(
        projeto_id=projeto_id, usuario_atual=usuario_atual, db=db
    )

    if resultado == "nao_encontrado":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto não encontrado no sistema.",
        )
    if resultado == "não_autorizado":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Você não tem permissão para cancelar este projeto.",
        )
    if resultado == "ja_concluido":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Não é possível cancelar um projeto já concluído.",
        )
    if resultado == "ja_cancelado":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este projeto já foi cancelado.",
        )

    return resultado


@router.post("/{projeto_id}/tarefas", response_model=schemas.TarefaResponse)
def criar_tarefa(
    projeto_id: int,
    tarefa: schemas.TarefaSchema,
    db: Session = Depends(get_db),
    usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual),
):

    resultado = crud.criar_tarefa(db=db, tarefa=tarefa, projeto_id=projeto_id)

    if not resultado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto não encontrado no sistema",
        )

    return resultado


@router.patch(
    "/{projeto_id}/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse
)
def atualizar_tarefa(
    projeto_id: int,
    tarefa_id: int,
    tarefa_update: schemas.TarefaUpdate,
    db: Session = Depends(get_db),
):
    resultado = crud.atualizar_tarefa(
        projeto_id=projeto_id, tarefa_id=tarefa_id, tarefa_update=tarefa_update, db=db
    )

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Essa tarefa não existe no sistema",
        )

    return resultado


@router.delete(
    "/{projeto_id}/tarefas/{tarefa_id}", response_model=schemas.MensagemResponse
)
def deletar_tarefa(
    projeto_id: int,
    tarefa_id: int,
    db: Session = Depends(get_db),
    usuario_atual: models.UsuarioModel = Depends(security.obter_usuario_atual),
):
    if not usuario_atual.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Apenas administradores podem deletar tarefas.",
        )

    resultado = crud.deletar_tarefa(projeto_id=projeto_id, tarefa_id=tarefa_id, db=db)

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Essa tarefa não existe no sistema",
        )

    return resultado


@router.get("/", response_model=list[schemas.ProjetoResponse])
def listar_projetos(db: Session = Depends(get_db)):
    return crud.listar_projetos(db=db)


@router.get("/{projeto_id}/tarefas", response_model=list[schemas.TarefaResponse])
def listar_tarefas(projeto_id: int, db: Session = Depends(get_db)):
    resultado = crud.listar_tarefas(projeto_id=projeto_id, db=db)

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto não encontrado no sistema.",
        )

    return resultado


@router.get("/{projeto_id}", response_model=schemas.ProjetoResponse)
def listar_por_projeto_id(projeto_id: int, db: Session = Depends(get_db)):
    resultado = crud.listar_por_projeto_id(projeto_id=projeto_id, db=db)

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto não encontrado no sistema.",
        )

    return resultado


@router.get("/{projeto_id}/progresso", response_model=schemas.ProgressoResponse)
def obter_progresso_projeto(projeto_id: int, db: Session = Depends(get_db)):
    resultado = crud.calcular_progresso_projeto(projeto_id=projeto_id, db=db)

    if resultado is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto não encontrado no sistema.",
        )

    return resultado
