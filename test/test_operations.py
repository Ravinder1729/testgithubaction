from src.math_operations import add, substract

def test_add():
    assert add(1,2) == 3
    assert add(0,0) == 0
    assert add(10,-10) == 0

def test_substract():
    assert substract(2,1) == 1
    assert substract(0,0) == 0
    assert substract(10,-10) == 20