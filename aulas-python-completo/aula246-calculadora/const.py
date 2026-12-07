from pathlib import Path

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
COLORS = dict(
    AZUL_1="#0088CC",
    CINZA='#888888',
    DOURADO='#888800',
    LARANJA='#FF6600',
    VERDE_1='#008800',
    VERDE_2='#008888',
    AZUL_2="#0066CC",
    VERMELHO='#CC2222',
    ROXO='#8822CC',
    AZUL_3="#2222CC",
    AMARELO='#AAAA00',
)
THEMES = 'dark', 'light', 'auto'

# números e ponto (Para checar os botões)
DIGIT_BUTTON = '0123456789.'
