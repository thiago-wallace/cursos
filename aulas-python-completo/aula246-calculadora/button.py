from PySide6.QtWidgets import QPushButton, QGridLayout
from const import BUTTON_SIZE, MEDIUM_FONT_SIZE, DIGIT_BUTTON


class Botao(QPushButton):
    def __init__(self, nome: str, *args, **kwargs):
        super().__init__(nome, *args, **kwargs)
        self.configurar()

    def configurar(self):
        self.setMinimumSize(BUTTON_SIZE, BUTTON_SIZE)
        fonte = self.font()
        fonte.setPixelSize(MEDIUM_FONT_SIZE)
        self.setFont(fonte)


class GridBotoes(QGridLayout):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self._mascara = [
            ['C', '<', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '', '.', '='],
        ]

        self._adicionar_botoes()

    def _adicionar_botoes(self):
        for i, linha in enumerate(self._mascara):
            for j, texto_botao in enumerate(linha):
                if texto_botao:
                    botao = Botao(texto_botao)
                    if texto_botao == '0':
                        self.addWidget(botao, i, j, 1, 2)
                    else:
                        self.addWidget(botao, i, j, 1, 1)
                    if texto_botao not in DIGIT_BUTTON:
                        botao.setProperty('cssClass', 'specialButton')
