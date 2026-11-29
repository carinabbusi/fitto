from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, EmailStr, Field, field_validator

FAIXAS = {
    "busto_cm": (60, 160),
    "torax_cm": (60, 160),
    "cintura_cm": (40, 150),
    "quadril_cm": (60, 170),
    "coxa_cm": (30, 90),
    "numero_calcado": (30, 48),
}

ROTULOS = {
    "busto_cm": "Busto",
    "torax_cm": "Tórax",
    "cintura_cm": "Cintura",
    "quadril_cm": "Quadril",
    "coxa_cm": "Coxa",
    "numero_calcado": "Calçado",
}


class UsuarioCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=72)
    consentimento_dados: bool = False

    @field_validator("nome")
    @classmethod
    def limpar_nome(cls, v: str) -> str:
        return " ".join(v.split())


class MedidasIn(BaseModel):
    busto_cm: Decimal = Field(ge=FAIXAS["busto_cm"][0], le=FAIXAS["busto_cm"][1], decimal_places=1)
    torax_cm: Decimal = Field(ge=FAIXAS["torax_cm"][0], le=FAIXAS["torax_cm"][1], decimal_places=1)
    cintura_cm: Decimal = Field(ge=FAIXAS["cintura_cm"][0], le=FAIXAS["cintura_cm"][1], decimal_places=1)
    quadril_cm: Decimal = Field(ge=FAIXAS["quadril_cm"][0], le=FAIXAS["quadril_cm"][1], decimal_places=1)
    coxa_cm: Decimal = Field(ge=FAIXAS["coxa_cm"][0], le=FAIXAS["coxa_cm"][1], decimal_places=1)
    numero_calcado: int = Field(ge=FAIXAS["numero_calcado"][0], le=FAIXAS["numero_calcado"][1])


class MedidasApi(BaseModel):
    busto: float
    torax: float
    cintura: float
    quadril: float
    coxa: float
    calcado: int


class RespostaApi(BaseModel):
    codigo: str
    unidade: str = "cm"
    medidas: MedidasApi
    atualizado_em: datetime


class Erro(BaseModel):
    detail: str
