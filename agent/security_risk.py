"""Classificação de risco simples e explicável para achados de segurança.

A escala é uma triagem qualitativa local; não substitui CVSS nem julgamento técnico.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class AvaliacaoRisco:
    """Resultado padronizado, mantendo justificativa e incerteza explícitas."""

    impacto: Optional[int]
    probabilidade: Optional[int]
    pontuacao: Optional[int]
    severidade: str
    prioridade: str
    justificativa: str


def avaliar_risco(
    impacto: Optional[int],
    probabilidade: Optional[int],
    justificativa: str,
) -> AvaliacaoRisco:
    """Classifica um achado pela matriz impacto (0–5) × probabilidade (1–5).

    Impacto zero significa que não foi demonstrado impacto de segurança e resulta
    em classificação informativa. Para qualquer outro caso, os dois níveis e uma
    justificativa técnica são necessários; sem eles a avaliação fica indeterminada.
    """
    if impacto is not None and (
        isinstance(impacto, bool) or not isinstance(impacto, int) or not 0 <= impacto <= 5
    ):
        raise ValueError("impacto deve ser um inteiro entre 0 e 5, ou None")
    if probabilidade is not None and (
        isinstance(probabilidade, bool)
        or not isinstance(probabilidade, int)
        or not 1 <= probabilidade <= 5
    ):
        raise ValueError("probabilidade deve ser um inteiro entre 1 e 5, ou None")

    justificativa = justificativa.strip() if isinstance(justificativa, str) else ""
    if impacto is None or probabilidade is None or not justificativa:
        return AvaliacaoRisco(
            impacto=impacto,
            probabilidade=probabilidade,
            pontuacao=None,
            severidade="indeterminada",
            prioridade="investigar",
            justificativa=justificativa
            or "Justificativa técnica ausente; reúna evidências antes de classificar.",
        )

    pontuacao = impacto * probabilidade
    if impacto == 0:
        severidade, prioridade = "informativa", "P4 - registrar"
    elif pontuacao <= 4:
        severidade, prioridade = "baixa", "P3 - planejar"
    elif pontuacao <= 9:
        severidade, prioridade = "média", "P2 - priorizar no backlog"
    elif pontuacao <= 16:
        severidade, prioridade = "alta", "P1 - correção prioritária"
    else:
        severidade, prioridade = "crítica", "P0 - mitigação imediata"

    return AvaliacaoRisco(
        impacto=impacto,
        probabilidade=probabilidade,
        pontuacao=pontuacao,
        severidade=severidade,
        prioridade=prioridade,
        justificativa=justificativa,
    )
