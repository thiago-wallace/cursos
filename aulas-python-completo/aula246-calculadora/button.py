from PySide6.QtWidgets import QPushButton, QGridLayout
from PySide6.QtCore import Slot
from const import BUTTON_SIZE, MEDIUM_FONT_SIZE, DIGIT_BUTTON
from display import Display
from func_utils import validar_numero
from info import Info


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
    def __init__(self, display: Display, info: Info, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # trazendo o display para esta classe, para os botões terem acesso ao display
        self.display = display
        self.info = info
        self._equacao = ''

        # máscara com o mapeamento dos botões da calculadora
        self._mascara = [
            ['C', '<', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '', '.', '='],
        ]
        # criar os botões
        self._adicionar_botoes()

    @property
    def equacao(self):
        return self._equacao

    @equacao.setter
    def equacao(self, valor: str):
        self._equacao = valor
        self.info = valor

    def _adicionar_botoes(self) -> None:
        # percorrendo todas as listas da máscara
        for i, linha in enumerate(self._mascara):
            for j, texto_botao in enumerate(linha):
                # criar um botão apenas se o texto do botão não estiver vazio
                if texto_botao:
                    botao = Botao(texto_botao)
                    # o botão 0 deverá ocupar o espaço de dois botões na horizontal
                    # demais botões ocuparão o espaço normal
                    if texto_botao == '0':
                        self.addWidget(botao, i, j, 1, 2)
                    else:
                        self.addWidget(botao, i, j, 1, 1)
                    # configurar cssClass para os botões que não são número nem ponto
                    if texto_botao not in DIGIT_BUTTON:
                        botao.setProperty('cssClass', 'specialButton')
                    # configurando uma ação para o botão
                    slot_botao = self._executar(self._digitar_display, botao)
                    botao.clicked.connect(slot_botao)

    def _executar(self, metodo, *args, **kwargs):
        @Slot()
        def inner_slot():
            return metodo(*args, **kwargs)
        return inner_slot

    def _digitar_display(self, botao: Botao) -> None:
        # atualizando o display com o dígito novo (sem aplicar ainda no display)
        display_atual = self.display.text() + botao.text()
        # apenar se o conteúdo atual do display for um número válido, aplicar no display
        if validar_numero(display_atual):
            self.display.setText(display_atual)
