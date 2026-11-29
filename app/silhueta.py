import math

from markupsafe import Markup

PX_POR_CM = 3.75
CX = 100


def _meia_largura(circunferencia) -> float:
    return float(circunferencia) / math.pi / 2 * PX_POR_CM


def _curva(pontos, fechada=True) -> str:
    n = len(pontos)
    d = f"M{pontos[0][0]:.1f},{pontos[0][1]:.1f} "
    for i in range(n if fechada else n - 1):
        p0 = pontos[(i - 1) % n]
        p1 = pontos[i]
        p2 = pontos[(i + 1) % n]
        p3 = pontos[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} "
    return d + "Z"


def silhueta_svg(medidas, cor="#111111", altura=220) -> Markup:
    b = _meia_largura(medidas.busto_cm)
    t = _meia_largura(medidas.torax_cm)
    c = _meia_largura(medidas.cintura_cm)
    q = _meia_largura(medidas.quadril_cm)

    y_busto, y_cintura, y_quadril = 110, 180, 240
    metade = [
        (CX, 40),
        (CX + 11, 44),
        (CX + 14, 52),
        (CX + b * 0.82, 70),
        (CX + b * 0.97, 86),
        (CX + b, y_busto),
        (CX + (b + c) / 2 + 2, 148),
        (CX + c, y_cintura),
        (CX + (c + q) / 2 + 4, 212),
        (CX + q, y_quadril),
        (CX + q * 0.92, 268),
        (CX, 276),
    ]
    contorno = metade + [(2 * CX - x, y) for x, y in reversed(metade[1:-1])]
    path = _curva(contorno)

    aneis = "".join(
        f'<ellipse cx="{CX}" cy="{y}" rx="{w + 3:.1f}" ry="{max(w * 0.17, 5):.1f}"/>'
        for y, w in ((y_busto, b), (y_cintura, c), (y_quadril, q))
    )
    largura_total = max(b, q) * 2 + 20
    x0 = CX - largura_total / 2
    svg = (
        f'<svg class="silhueta" viewBox="{x0:.1f} 30 {largura_total:.1f} 255" height="{altura}" '
        f'role="img" aria-label="Silhueta gerada a partir das medidas">'
        f'<g fill="none" stroke="{cor}" stroke-linejoin="round">'
        f'<path d="{path}" stroke-width="1.8"/>'
        f'<line x1="{CX}" y1="34" x2="{CX}" y2="40" stroke-width="1.8"/>'
        f'<g stroke-width="1.1">{aneis}</g></g></svg>'
    )
    return Markup(svg)
