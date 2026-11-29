from fastapi import APIRouter, Depends, HTTPException, Path, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import Erro, MedidasApi, RespostaApi
from app.services import consultar_por_codigo

router = APIRouter(prefix="/api/v1", tags=["Medidas"])


@router.get(
    "/medidas/{codigo}",
    response_model=RespostaApi,
    summary="Consultar medidas por código",
    description=(
        "Retorna as medidas da cliente a partir do código Fitto informado por ela. "
        "A resposta nunca contém nome ou e-mail. Códigos excluídos ou substituídos retornam 404."
    ),
    responses={404: {"model": Erro, "description": "Código não encontrado ou excluído"}},
)
def medidas_por_codigo(
    request: Request,
    codigo: str = Path(min_length=8, max_length=8, examples=["K7M2X9QA"]),
    db: Session = Depends(get_db),
):
    registro = consultar_por_codigo(db, codigo, request.headers.get("user-agent"))
    if registro is None:
        raise HTTPException(status_code=404, detail="Código não encontrado")

    m = registro.medidas
    return RespostaApi(
        codigo=registro.codigo,
        medidas=MedidasApi(
            busto=float(m.busto_cm),
            torax=float(m.torax_cm),
            cintura=float(m.cintura_cm),
            quadril=float(m.quadril_cm),
            coxa=float(m.coxa_cm),
            calcado=m.numero_calcado,
        ),
        atualizado_em=m.atualizado_em,
    )
