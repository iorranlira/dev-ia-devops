# loja

Código de uma pequena loja online de Campina Grande. A loja opera no horário local
de Campina Grande, e é por esse calendário que o financeiro fecha o caixa de cada dia.

## Rodando

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
ruff check .
pytest
python -m loja            # relatório de vendas por dia de dados/pedidos.json
```
