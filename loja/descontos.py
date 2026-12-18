"""Regras de desconto."""


def apply_discount(valor_centavos: int, percentual: int) -> int:
    """Aplica um desconto percentual (0 a 100) e arredonda para baixo."""
    if not 0 <= percentual <= 100:
        raise ValueError("percentual deve estar entre 0 e 100")
    return valor_centavos * (100 - percentual) // 100
