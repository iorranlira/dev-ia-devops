from datetime import datetime, timezone

from loja.relatorio import vendas_por_dia


def instante(ano, mes, dia, hora, minuto=0):
    """Instante em UTC, no formato gravado pelo sistema de pagamentos."""
    return int(datetime(ano, mes, dia, hora, minuto, tzinfo=timezone.utc).timestamp())


def test_pedidos_no_meio_do_dia_somam_no_mesmo_dia():
    pedidos = [
        {"criado_em": instante(2026, 3, 10, 15), "valor_centavos": 1000},
        {"criado_em": instante(2026, 3, 10, 18), "valor_centavos": 2500},
    ]
    assert vendas_por_dia(pedidos) == {"2026-03-10": 3500}


def test_pedido_feito_a_noite_conta_no_dia_da_loja():
    # Pedido feito às 22h30 do dia 1º de março no horário da loja.
    pedidos = [{"criado_em": instante(2026, 3, 2, 1, 30), "valor_centavos": 4990}]
    assert vendas_por_dia(pedidos) == {"2026-03-01": 4990}


def test_dias_saem_em_ordem():
    pedidos = [
        {"criado_em": instante(2026, 3, 12, 15), "valor_centavos": 100},
        {"criado_em": instante(2026, 3, 11, 15), "valor_centavos": 200},
    ]
    assert list(vendas_por_dia(pedidos)) == ["2026-03-11", "2026-03-12"]
