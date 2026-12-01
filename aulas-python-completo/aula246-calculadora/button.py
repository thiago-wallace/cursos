from PySide6.QtWidgets import QPushButton
from const import BUTTON_SIZE, BIG_FONT_SIZE


class Botao(QPushButton):
    def __init__(self, nome: str, *args, **kwargs):
        super().__init__(nome, *args, **kwargs)
        self.configurar()

    def configurar(self):
        self.setMinimumSize(BUTTON_SIZE, BUTTON_SIZE)
        fonte = self.font()
        fonte.setPixelSize(BIG_FONT_SIZE)
        self.setFont(fonte)
