from pydantic import BaseModel, Field, field_validator
from datetime import date
from typing import Optional

#entrada de dados
class ProjetoSchema(BaseModel):
    nome: str
    inicio: date
    termino:date
    descricao:str

    class Config():
        from_attributes = True

class TarefaSchema(BaseModel):
    nome:str
    responsavel:str
    descricao:str

    class Config():
        from_attributes = True

class TarefaResponse(TarefaSchema):
    id:int
    concluida:bool

    class Config():
        from_attributes = True
#saida de dados

class ProjetoResponse(ProjetoSchema):
    id:int
    concluido:bool
    cancelado: bool
    tarefas: list[TarefaResponse] = []

    class Config():
        from_attributes = True

class TarefaUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    concluida: Optional[bool] = None   

    class Config():
        from_attributes = True

class MensagemResponse(BaseModel):
    mensagem:str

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
    senha: str = Field(max_length=64, description="A senha deve ter no minimo 8 caracteres.")

    class Config:
        from_attributes = True 

class UsuarioResponse(BaseModel): #Com o baseModel, nos criamos a classe do zero e não trazemos dados sensiveis do UsuarioCreate
    id: int
    email: str
    nome:str
    sobrenome:str
    ativo:bool
    admin:bool

    class Config:
        from_attributes = True

class UsuarioUpdate(BaseModel):
    admin:Optional[bool] = None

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


