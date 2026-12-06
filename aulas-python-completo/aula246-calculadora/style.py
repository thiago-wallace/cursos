from qdarktheme import setup_theme
from const import COLORS, THEMES
from func_utils import multiplicar_cor_hex

cor = COLORS['AZUL_1']

qss = f"""
    QPushButton[cssClass="specialButton"] {{
        color: #FFFFFF;
        background: {cor};
    }}
    QPushButton[cssClass="specialButton"]:hover {{
        color: #FFFFFF;
        background: {multiplicar_cor_hex(cor, 0.8)};
    }}
    QPushButton[cssClass="specialButton"]:pressed {{
        color: #FFFFFF;
        background: {multiplicar_cor_hex(cor, 0.6)};
    }}
"""

tema = {
    'theme': THEMES[0],
    'custom_colors': {
        'primary': cor,
        '[light]': {
            'background': "#DDDDDD",
            'border': cor,
        },
    },
    'additional_qss': qss,
}


def aplicar_tema():
    setup_theme(**tema)
