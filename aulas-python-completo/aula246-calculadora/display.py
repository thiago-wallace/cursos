from PySide6.QtWidgets import QLineEdit
from PySide6.QtCore import Qt
from const import BIG_FONT_SIZE, MARGIN, DISPLAY_WIDTH


class Display(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configurar()

    def configurar(self):
        # tamanho da fonte
        self.setStyleSheet(f'font-size: {BIG_FONT_SIZE}px;')
        # tamanho mínimo de altura
        self.setMinimumHeight(BIG_FONT_SIZE * 2)
        # tamanho mínimo de largura
        self.setMinimumWidth(DISPLAY_WIDTH)
        # configurando margem - configurando a mesma margem para os 4 lados (esquerda, direita, cima, baixo),
        # utilizando list comprehension
        margem = [MARGIN for _ in range(4)]
        self.setTextMargins(*margem)
        # alinhando o texto a direita, necessário utilizar Qt.AlignmentFlag
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
        # bloqueando o display (provisório)
        self.setReadOnly(True)
