from pathlib import Path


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
        cor_dividida += (hexa)
    print(cor_dividida)
    return cor_dividida


# caminho do icon / logo
ROOT = Path(__file__).parent
ICON_CALC = ROOT / 'files' / 'icon_calc.png'

# tamanho padrão
BIG_FONT_SIZE = 40
MEDIUM_FONT_SIZE = 30
SMALL_FONT_SIZE = 20
MARGIN = 10
DISPLAY_WIDTH = 400
BUTTON_SIZE = 70

# cores
PRIMARY_COLOR_1 = "#0066CC"
PRIMARY_COLOR_2 = multiplicar_cor_hex(PRIMARY_COLOR_1, 0.8)
PRIMARY_COLOR_3 = multiplicar_cor_hex(PRIMARY_COLOR_1, 0.6)

# números e ponto (Para checar os botões)
DIGIT_BUTTON = '0123456789.'
