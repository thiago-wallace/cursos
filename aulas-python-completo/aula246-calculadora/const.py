from pathlib import Path
from func_utils import multiplicar_cor_hex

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
PRIMARY_COLOR_1 = "#0088CC"
PRIMARY_COLOR_2 = multiplicar_cor_hex(PRIMARY_COLOR_1, 0.8)
PRIMARY_COLOR_3 = multiplicar_cor_hex(PRIMARY_COLOR_1, 0.6)

# números e ponto (Para checar os botões)
DIGIT_BUTTON = '0123456789.'
