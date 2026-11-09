from datetime import datetime, timezone

from sqlalchemy import (Boolean, Column, DateTime, ForeignKey, Integer,
                        Numeric, SmallInteger, String)
from sqlalchemy.orm import relationship

from app.database import Base


def agora():
    return datetime.now(timezone.utc)


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    senha_hash = Column(String(255), nullable=False)
    consentimento_dados = Column(Boolean, default=False)  # LGPD
    criado_em = Column(DateTime(timezone=True), default=agora)

    medidas = relationship("Medidas", back_populates="usuario",
                           uselist=False, cascade="all, delete-orphan")


class Medidas(Base):
    __tablename__ = "medidas"

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"),
                        unique=True, nullable=False)
    busto_cm = Column(Numeric(5, 1), nullable=False)
    torax_cm = Column(Numeric(5, 1), nullable=False)
    cintura_cm = Column(Numeric(5, 1), nullable=False)
    quadril_cm = Column(Numeric(5, 1), nullable=False)
    coxa_cm = Column(Numeric(5, 1), nullable=False)
    numero_calcado = Column(SmallInteger, nullable=False)
    criado_em = Column(DateTime(timezone=True), default=agora)
    atualizado_em = Column(DateTime(timezone=True), default=agora, onupdate=agora)

    usuario = relationship("Usuario", back_populates="medidas")
    codigos = relationship("CodigoAcesso", back_populates="medidas",
                           cascade="all, delete-orphan")


class CodigoAcesso(Base):
    __tablename__ = "codigos_acesso"

    id = Column(Integer, primary_key=True)
    medidas_id = Column(Integer, ForeignKey("medidas.id", ondelete="CASCADE"),
                        nullable=False)
    codigo = Column(String(8), unique=True, nullable=False, index=True)
    ativo = Column(Boolean, default=True)
    criado_em = Column(DateTime(timezone=True), default=agora)
    revogado_em = Column(DateTime(timezone=True), nullable=True)

    medidas = relationship("Medidas", back_populates="codigos")
    consultas = relationship("ConsultaApi", back_populates="codigo",
                             cascade="all, delete-orphan")


class ConsultaApi(Base):
    __tablename__ = "consultas_api"

    id = Column(Integer, primary_key=True)
    codigo_id = Column(Integer, ForeignKey("codigos_acesso.id", ondelete="CASCADE"),
                       nullable=False)
    consultado_em = Column(DateTime(timezone=True), default=agora)
    origem = Column(String(255), nullable=True)

    codigo = relationship("CodigoAcesso", back_populates="consultas")
