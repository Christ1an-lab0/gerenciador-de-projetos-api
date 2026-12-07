from pydantic import BaseModel, Field, model_validator
from datetime import date
from typing import Optional


# entrada de dados
class ProjetoSchema(BaseModel):
    nome: str
    inicio: date
    termino: date
    descricao: str

    @model_validator(mode="after")
    def validar_datas(self):
        if self.termino < self.inicio:
            raise ValueError(
                "Atenção! A data de termino não pode ser anterior à data de inicio."
            )
        return self

    class Config:
        from_attributes = True


class TarefaSchema(BaseModel):
    nome: str
    responsavel: str
    descricao: str

    class Config:
        from_attributes = True


class TarefaResponse(TarefaSchema):
    id: int
    concluida: bool

    class Config:
        from_attributes = True


# saida de dados


class ProjetoResponse(BaseModel):
    id: int
    nome: str
    inicio: date
    termino: date
    descricao: str
    concluido: bool
    cancelado: bool
    tarefas: list[TarefaResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True


class TarefaUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    concluida: Optional[bool] = None

    class Config:
        from_attributes = True


class MensagemResponse(BaseModel):
    mensagem: str

    class Config:
        from_attributes = True


class ProgressoResponse(BaseModel):
    projeto_id: int
    titulo: str
    total_tarefas: int
    tarefas_concluidas: int
    progresso: float

    class Config:
        from_attributes = True


class UsuarioCreate(BaseModel):
    email: str
    nome: str
    sobrenome: str
    senha: str = Field(
        min_length=8,
        max_length=64,
        description="A senha deve ter entre 8 e 64 caracteres.",
    )

    class Config:
        from_attributes = True


class UsuarioResponse(
    BaseModel
):  # Com o baseModel, nos criamos a classe do zero e não trazemos dados sensiveis do UsuarioCreate
    id: int
    email: str
    nome: str
    sobrenome: str
    ativo: bool
    admin: bool

    class Config:
        from_attributes = True


class UsuarioUpdate(BaseModel):
    admin: Optional[bool] = None

    class Config:
        from_attributes = True


class Autenticacao(BaseModel):
    email: str
    senha: str

    class Config:
        from_attributes = True


class RequsicaoRefresh(BaseModel):
    refresh_token: str

    class Config:
        from_attributes = True
