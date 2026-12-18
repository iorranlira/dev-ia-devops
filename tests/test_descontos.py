import pytest

from loja.descontos import apply_discount


def test_desconto_simples():
    assert apply_discount(10000, 10) == 9000


def test_desconto_arredonda_para_baixo():
    assert apply_discount(999, 10) == 899


@pytest.mark.parametrize("percentual", [-1, 101])
def test_percentual_invalido(percentual):
    with pytest.raises(ValueError):
        apply_discount(1000, percentual)
