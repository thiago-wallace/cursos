# multiplicador de cor em hexadecimal, deixando a cor mais clara (ao multiplicar por > 1)
# ou mais escura (ao multiplicar por < 1), mantendo a proporção da cor
def multiplicar_cor_hex(cor_hex: str, fator: float):
    cor_dividida = '#'
    for i in range(3):
        indice = i * 2 + 1
        decimal = int(cor_hex[indice:indice+2], 16) * fator
        inteiro = int(decimal)
        hexa = hex(inteiro)[2:]
        if len(hexa) == 1:
            hexa = '0' + hexa
        cor_dividida += hexa
    return cor_dividida


# validar se um valor digitado em str é um número válido
def validar_numero(numero: str) -> bool:
    try:
        float(numero)
        return True
    except ValueError:
        return False
