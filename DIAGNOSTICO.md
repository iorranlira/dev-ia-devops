# Diagnóstico

<!-- Preencha cada seção abaixo. Não renomeie nem remova os títulos: a correção é automática
     e procura exatamente estes títulos. Comentários como este são ignorados. -->

## Agente e modelo
OpenCode, com o modelo Big Pickle (opencode/big-pickle). O agente criou o workflow e o
Dockerfile, interpretou o log da falha, propôs a correção e validou a suíte em fusos
diferentes; as decisões de aceitar a proposta e os commits/pushes foram minhas.

## Trecho do log entregue ao agente
Run pytest
============================= test session starts ==============================
platform linux -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0
rootdir: /home/runner/work/dev-ia-devops/dev-ia-devops
configfile: pyproject.toml
testpaths: tests
collected 7 items

tests/test_descontos.py ....                                             [ 57%]
tests/test_relatorio.py .F.                                              [100%]

=================================== FAILURES ===================================
________________ test_pedido_feito_a_noite_conta_no_dia_da_loja ________________

    def test_pedido_feito_a_noite_conta_no_dia_da_loja():
        # Pedido feito às 22h30 do dia 1º de março no horário da loja.
        pedidos = [{"criado_em": instante(2026, 3, 2, 1, 30), "valor_centavos": 4990}]
>       assert vendas_por_dia(pedidos) == {"2026-03-01": 4990}
E       AssertionError: assert {'2026-03-02': 4990} == {'2026-03-01': 4990}
E
E         Left contains 1 more item:
E         {'2026-03-02': 4990}
E         Right contains 1 more item:
E         {'2026-03-01': 4990}
E
E         Full diff: (-: missing in left side, +: extra in left side)
E           {
E         -     '2026-03-01': 4990,
E         ?               ^
E         +     '2026-03-02': 4990,
E         ?               ^
E           }

tests/test_relatorio.py:22: AssertionError
=========================== short test summary info ============================
FAILED tests/test_relatorio.py::test_pedido_feito_a_noite_conta_no_dia_da_loja - AssertionError: assert {'2026-03-02': 4990} == {'2026-03-01': 4990}

  Left contains 1 more item:
  {'2026-03-02': 4990}
  Right contains 1 more item:
  {'2026-03-01': 4990}

  Full diff: (-: missing in left side, +: extra in left side)
    {
  -     '2026-03-01': 4990,
  ?               ^
  +     '2026-03-02': 4990,
  ?               ^
    }
========================= 1 failed, 6 passed in 0.06s ==========================
Error: Process completed with exit code 1.

## Causa apontada pelo agente
O agente apontou uma dependência de fuso horário em `loja/relatorio.py`. A função
`data_do_pedido` chamava `datetime.fromtimestamp(criado_em)` sem passar o fuso, então a data
do pedido era calculada com o timezone local da máquina que executava o código.

O teste constrói o instante em UTC (`2026-03-02 01:30 UTC`), que no horário da loja
(Campina Grande, UTC−3) é `2026-03-01 22:30` e deve entrar no relatório do dia 01. Na minha
máquina o fuso local era `-03`, então o teste passava; no runner do GitHub o fuso é UTC,
então `fromtimestamp` devolvia `2026-03-02` e a asserção falhava. Não era problema de
arredondamento, de soma dos centavos nem de ordem dos dias.

## A causa estava certa?
Sim. Verifiquei de três formas: (1) o próprio log mostrava `{'2026-03-02': 4990}` onde o
esperado era `{'2026-03-01': 4990}`, ou seja, exatamente um dia de diferença; (2) rodei
`date` na minha máquina e confirmei o fuso local `-03`, enquanto o runner do GitHub roda em
UTC; (3) a suíte passou localmente e falhou só no CI, e depois da correção passou com
`TZ=UTC`, `TZ=America/Sao_Paulo` e `TZ=Pacific/Kiritimati`. Isso confirma que a variável
determinante era o fuso do ambiente, não os dados nem a regra de negócio.

O agente também rejeitou a correção tentadora de definir `TZ=America/Fortaleza` no workflow
ou no Dockerfile: isso esconderia o erro e violaria a regra de que a correção deve funcionar
em qualquer máquina. Por isso a conversão passou a ser explícita no código.

## Correção aplicada
Alterei somente `loja/relatorio.py` (nenhum arquivo em `tests/` foi tocado):

- adicionei `from datetime import datetime, timedelta, timezone` e a constante
  `HORARIO_DA_LOJA = timezone(timedelta(hours=-3))`;
- `data_do_pedido` agora converte o timestamp primeiro para UTC com
  `datetime.fromtimestamp(criado_em, tz=timezone.utc)`, depois usa
  `.astimezone(HORARIO_DA_LOJA)` antes de `.date().isoformat()`.

Escolhi um offset fixo de −3 em vez de `ZoneInfo("America/Fortaleza")` para não depender da
presença do banco `tzdata` na imagem `python:3.12-slim` nem de configuração externa. Antes do
commit validei `ruff check .` e `pytest` nos fusos UTC, America/Sao_Paulo e
Pacific/Kiritimati: 7 testes passaram em todos. O primeiro run com falha no job `test` ficou
registrado no histórico; o commit `b7f8ad4` corrigiu o problema e o run seguinte da `main`
ficou verde nos três jobs (`lint`, `test` e `build`).
