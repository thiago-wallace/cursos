from qdarktheme import setup_theme
from const import PRIMARY_COLOR_1, PRIMARY_COLOR_2, PRIMARY_COLOR_3

qss = f"""
    QPushButton[cssClass="specialButton"] {{
        color: #fff;
        background: {PRIMARY_COLOR_1};
    }}
    QPushButton[cssClass="specialButton"]:hover {{
        color: #fff;
        background: {PRIMARY_COLOR_2};
    }}
    QPushButton[cssClass="specialButton"]:pressed {{
        color: #fff;
        background: {PRIMARY_COLOR_3};
    }}
"""

tema = {
    'theme': 'dark',
    'custom_colors': {'primary': PRIMARY_COLOR_1},
    'additional_qss': qss,
}


def aplicar_tema():
    setup_theme(**tema)
