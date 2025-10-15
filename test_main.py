import pytest
from main import calcular_ir  

def test_faixa_isenta():
    assert calcular_ir(1000.00) == 0.0   
    assert calcular_ir(2259.20) == 0.0   

def test_faixa_7_5():
    salario = 2826.65
    esperado = round((salario * 0.075) - 169.44, 2)
    assert round(calcular_ir(salario), 2) == esperado

def test_faixa_15():
    salario = 3751.05
    esperado = round((salario * 0.15) - 381.44, 2)
    assert round(calcular_ir(salario), 2) == esperado

def test_faixa_22_5():
    salario = 4664.68
    esperado = round((salario * 0.225) - 662.77, 2)
    assert round(calcular_ir(salario), 2) == esperado

def test_faixa_27_5():
    salario = 50000.00
    esperado = round((salario * 0.275) - 896.00, 2)
    assert round(calcular_ir(salario), 2) == esperado

def test_salario_zero():
    assert round(calcular_ir(0.0), 2) == 0.0

def test_salario_negativo():
    with pytest.raises(ValueError):
        calcular_ir(-1.0)

def test_entrada_nao_numerica():
    with pytest.raises(TypeError):
        calcular_ir("texto")

def test_entrada_nula():
    with pytest.raises(TypeError):
        calcular_ir(None)

@pytest.mark.parametrize("salario,esperado", [
    (0.01, 0.0),                                   
    (2259.19, 0.0),                                
    (2259.21, round((2259.21 * 0.075) - 169.44, 2)),  
    (2826.64, round((2826.64 * 0.075) - 169.44, 2)),  
    (2826.66, round((2826.66 * 0.15) - 381.44, 2)),   
    (3751.06, round((3751.06 * 0.225) - 662.77, 2)),  
    (4664.69, round((4664.69 * 0.275) - 896.00, 2)),  
])
def test_valores_limite(salario, esperado):
    assert round(calcular_ir(salario), 2) == esperado
