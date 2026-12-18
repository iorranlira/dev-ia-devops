"""Imprime o relatório de vendas por dia a partir de um arquivo JSON de pedidos.

Uso: python -m loja [caminho/para/pedidos.json]
"""

import json
import sys
from pathlib import Path

from loja.relatorio import vendas_por_dia

ARQUIVO_PADRAO = Path(__file__).resolve().parent.parent / "dados" / "pedidos.json"


def main() -> None:
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else ARQUIVO_PADRAO
    pedidos = json.loads(caminho.read_text(encoding="utf-8"))
    for dia, total in vendas_por_dia(pedidos).items():
        print(f"{dia}  R$ {total / 100:>10.2f}")


if __name__ == "__main__":
    main()
