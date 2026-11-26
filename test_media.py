import pytest
from media import calcular_media

def test_media_abaixo():
    assert calcular_media(4, 5) == 4.5

def test_media_igual():
    assert calcular_media(6, 6) == 6

def test_media_acima():
    assert calcular_media(8, 10) == 9

def test_nota_zero():
    assert calcular_media(0, 10) == 5

def test_nota_dez():
    assert calcular_media(10, 10) == 10

def test_nota_invalida():
    with pytest.raises(ValueError):
        calcular_media(12, 8)

def test_nota_negativa():
    with pytest.raises(ValueError):
        calcular_media(-2, 8)