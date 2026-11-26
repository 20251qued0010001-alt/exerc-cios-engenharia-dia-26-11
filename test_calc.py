#1
from calc import soma, subtrair, multiplicar

def test_soma():
    assert soma(2, 3) == 5

def test_soma_negativo():
    assert soma(-1, 1) == 0

def test_subtrair():
    assert subtrair(5, 3) == 2

def test_subtrair_negativo():
    assert subtrair(-2, 3) == -5

def test_multiplicar():
    assert multiplicar(4, 2) == 8

def test_multiplicar_zero():
    assert multiplicar(5, 0) == 0

