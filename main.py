def calcular_ir(salario: float) -> float:
    if not isinstance(salario, (int, float)):
        raise TypeError("Entrada inválida: salário deve ser numérico.")
    if salario < 0:
        raise ValueError("Entrada inválida: salário não pode ser negativo.")
    if salario == 0:
        return 0.0  

    if salario <= 2259.20:
        aliquota = 0.0
        deducao = 0.0
    elif salario <= 2826.65:
        aliquota = 0.075
        deducao = 169.44
    elif salario <= 3751.05:
        aliquota = 0.15
        deducao = 381.44
    elif salario <= 4664.68:
        aliquota = 0.225
        deducao = 662.77
    else:
        aliquota = 0.275
        deducao = 896.00

    ir = (salario * aliquota) - deducao
    return max(ir, 0.0)  