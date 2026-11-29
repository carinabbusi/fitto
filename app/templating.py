from pathlib import Path

from fastapi.templating import Jinja2Templates

from app.schemas import FAIXAS, ROTULOS
from app.silhueta import silhueta_svg

templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
templates.env.globals.update(FAIXAS=FAIXAS, ROTULOS=ROTULOS, silhueta=silhueta_svg)


def cm(valor) -> str:
    if valor is None:
        return ""
    texto = f"{float(valor):.1f}".rstrip("0").rstrip(".")
    return texto.replace(".", ",")


templates.env.filters["cm"] = cm
