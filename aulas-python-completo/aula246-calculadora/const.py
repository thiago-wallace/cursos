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
    PRATA='#888888',
    OURO='#888800',
    LARANJA='#FF6600',
    VERDE='#008800',
    AZUL_2="#0066CC",
    VERMELHO='#CC2222',
    ROXO='#8800CC',
    AZUL_3="#2222CC",
)
THEMES = 'dark', 'light', 'auto'

# números e ponto (Para checar os botões)
DIGIT_BUTTON = '0123456789.'
