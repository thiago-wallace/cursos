from qdarktheme import setup_theme
from const import PRIMARY_COLOR_1, PRIMARY_COLOR_2, PRIMARY_COLOR_3

qss = f"""
    PushButton[cssClass="specialButton"] {{
        color: #fff;
        background: {PRIMARY_COLOR_1};
    }}
    PushButton[cssClass="specialButton"]:hover {{
        color: #fff;
        background: {PRIMARY_COLOR_2};
    }}
    PushButton[cssClass="specialButton"]:pressed {{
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
