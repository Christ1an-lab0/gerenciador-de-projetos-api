from sqlalchemy.orm import Session
from app.infra.database.models import ProjetoModel, TarefaModel, UsuarioModel
from app import schemas
from app import security


def criar_projeto(db: Session, projeto: schemas.ProjetoSchema):
    db_projeto = ProjetoModel(
        nome=projeto.nome,
        inicio=projeto.inicio,
        termino=projeto.termino,
        descricao=projeto.descricao,
    )
    db.add(db_projeto)
    db.commit()
    db.refresh(db_projeto)

    return db_projeto


def criar_tarefa(db: Session, tarefa: schemas.TarefaSchema, projeto_id: int):
    projeto = db.query(ProjetoModel).filter(ProjetoModel.id == projeto_id).first()

    if not projeto:
        return None

    db_tarefa = TarefaModel(
        nome=tarefa.nome,
        responsavel=tarefa.responsavel,
        descricao=tarefa.descricao,
        projeto_id=projeto_id,
    )

    db.add(db_tarefa)
    db.commit()
    db.refresh(db_tarefa)

    return db_tarefa


def listar_projetos(db: Session):
    return db.query(ProjetoModel).all()


def listar_tarefas(projeto_id: int, db: Session):
    projeto = db.query(ProjetoModel).filter(ProjetoModel.id == projeto_id).first()

    if not projeto:
        return None

    return db.query(TarefaModel).filter(TarefaModel.projeto_id == projeto_id).all()


def listar_por_projeto_id(projeto_id: int, db: Session):
    return db.query(ProjetoModel).filter(ProjetoModel.id == projeto_id).first()


def atualizar_tarefa(
    projeto_id: int, tarefa_id: int, tarefa_update: schemas.TarefaUpdate, db: Session
):
    tarefa = (
        db.query(TarefaModel)
        .filter(TarefaModel.id == tarefa_id, TarefaModel.projeto_id == projeto_id)
        .first()
    )

    if not tarefa:
        return None

    dados_atualizados = tarefa_update.model_dump(exclude_unset=True)
    for chave, valor in dados_atualizados.items():
        setattr(tarefa, chave, valor)

    db.commit()
    db.refresh(tarefa)

    return tarefa


def deletar_tarefa(projeto_id: int, tarefa_id: int, db: Session):
    tarefa_deletar = (
        db.query(TarefaModel)
        .filter(TarefaModel.id == tarefa_id, TarefaModel.projeto_id == projeto_id)
        .first()
    )

    if not tarefa_deletar:
        return None

    db.delete(tarefa_deletar)
    db.commit()

    return {"mensagem": "Tarefa deletada com sucesso"}


def cancelar_projeto(projeto_id: int, usuario_atual: UsuarioModel, db: Session):
    projeto = db.query(ProjetoModel).filter(ProjetoModel.id == projeto_id).first()

    if not projeto:
        return "nao_encontrado"

    if not usuario_atual.admin:
        return "não_autorizado"

    if projeto.concluido:
        return "ja_concluido"

    if projeto.cancelado:
        return "ja_cancelado"

    projeto.em_andamento = False
    projeto.cancelado = True

    db.commit()
    db.refresh(projeto)

    return projeto


def calcular_progresso_projeto(projeto_id: int, db: Session):
    projeto = db.query(ProjetoModel).filter(ProjetoModel.id == projeto_id).first()

    if not projeto:
        return None

    num_tarefas = len(projeto.tarefas)

    tarefas_concluidas = sum(1 for tarefa in projeto.tarefas if tarefa.concluida)

    progresso = 0.0

    if num_tarefas > 0:
        progresso = (tarefas_concluidas / num_tarefas) * 100

    return {
        "projeto_id": projeto.id,
        "titulo": projeto.nome,
        "total_tarefas": num_tarefas,
        "tarefas_concluidas": tarefas_concluidas,
        "progresso": round(progresso, 2),
    }


def buscar_usuario(email: str, db: Session):
    return db.query(UsuarioModel).filter(UsuarioModel.email == email).first()


def criar_usuario(novo_usuario: schemas.UsuarioCreate, db: Session):
    senha_criptograda = security.criar_hash_senha(novo_usuario.senha)

    db_usuario = UsuarioModel(
        email=novo_usuario.email,
        nome=novo_usuario.nome,
        sobrenome=novo_usuario.sobrenome,
        senha=senha_criptograda,
    )

    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario


def listar_usuarios(db: Session):
    return db.query(UsuarioModel).all()


def buscar_usuario_id(usuario_id: int, db: Session):
    return db.query(UsuarioModel).filter(UsuarioModel.id == usuario_id).first()


def deletar_usuario(usuario_id: int, usuario_atual: UsuarioModel, db: Session):
    if not usuario_atual.admin:
        return "não_autorizado"

    if usuario_id == usuario_atual.id:
        return "auto_exclusao"

    usuario = db.query(UsuarioModel).filter(UsuarioModel.id == usuario_id).first()

    if not usuario:
        return "nao_encontrado"

    db.delete(usuario)
    db.commit()

    return {"mensagem": "Usuario deletado com sucesso"}


def definir_usuario_como_admin(
    usuario_id: int,
    definir_admin: schemas.UsuarioUpdate,
    usuario_atual: UsuarioModel,
    db: Session,
):
    if not usuario_atual.admin:
        return "nao_autorizado"

    if usuario_atual.id == usuario_id:
        return "auto_modificacao"

    if definir_admin.admin is None:
        return "dados_invalidos"

    usuario = db.query(UsuarioModel).filter(UsuarioModel.id == usuario_id).first()

    if not usuario:
        return None

    dados_atualizados = definir_admin.model_dump(exclude_unset=True)
    for chave, valor in dados_atualizados.items():
        setattr(usuario, chave, valor)

    db.commit()
    db.refresh(usuario)

    return usuario
