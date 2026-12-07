from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, Integer, Date, ForeignKey
from datetime import date


class Base(DeclarativeBase):
    pass


class ProjetoModel(Base):
    __tablename__ = "projetos"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String, nullable=False)
    inicio: Mapped[date] = mapped_column(Date, nullable=False)
    termino: Mapped[date] = mapped_column(Date, nullable=False)
    em_andamento: Mapped[bool] = mapped_column(Boolean, default=True)
    descricao: Mapped[str] = mapped_column(String, nullable=False)
    concluido: Mapped[bool] = mapped_column(Boolean, default=False)
    cancelado: Mapped[bool] = mapped_column(Boolean, default=False)

    tarefas: Mapped[list["TarefaModel"]] = relationship(
        "TarefaModel", back_populates="projeto", cascade="all,delete-orphan"
    )


class TarefaModel(Base):
    __tablename__ = "tarefas"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String, nullable=False)
    responsavel: Mapped[str] = mapped_column(String, nullable=False)
    descricao: Mapped[str] = mapped_column(String, nullable=False)
    em_andamento: Mapped[bool] = mapped_column(Boolean, default=True)
    concluida: Mapped[bool] = mapped_column(Boolean, default=False)
    projeto_id: Mapped[int] = mapped_column(Integer, ForeignKey("projetos.id"))

    projeto: Mapped["ProjetoModel"] = relationship(
        "ProjetoModel", back_populates="tarefas"
    )


class UsuarioModel(Base):
    __tablename__ = "usuario"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    nome: Mapped[str] = mapped_column(String, nullable=False)
    sobrenome: Mapped[str] = mapped_column(String, nullable=False)
    senha: Mapped[str] = mapped_column(String, nullable=False)
    ativo: Mapped[bool] = mapped_column(default=True)
    admin: Mapped[bool] = mapped_column(default=False)
