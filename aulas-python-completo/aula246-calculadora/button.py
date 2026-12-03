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
        # trazendo o display e o info para esta classe, para os botões terem acesso ao display e info
        self.display = display
        self.info = info
        # variável para guardar a equação atual (em str)
        self._equacao = ''
        # iniciar variáveis para guardar os valores da esquerda, direira e da operação matemática
        self._reiniciar_valores()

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

    # getter para a variável _equacao
    @property
    def equacao(self):
        return self._equacao
    # setter para a variável _equacao, alterando também o info

    @equacao.setter
    def equacao(self, valor: str):
        self._equacao = valor
        self.info.setText(valor)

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
                    # configurar botões que não são número nem ponto (botões especiais)
                    if texto_botao not in DIGIT_BUTTON:
                        # configurar Property cssClass
                        botao.setProperty('cssClass', 'specialButton')
                        # configurando uma ação para o botão
                        slot_botao = self._executar(self._acao_especial, botao)
                    # configurar botões de número e ponto (botões digitadores)
                    else:
                        # configurando uma ação para o botão
                        slot_botao = self._executar(
                            self._digitar_display, botao)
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

    def _acao_especial(self, botao: Botao):
        if botao.text() == 'C':
            self._limpar()

        if botao.text() in '+-*/':
            self._configurar_operacao(botao.text())

    def _limpar(self):
        self.display.clear()
        self._reiniciar_valores()
        self.equacao = ''

    # iniciar (ou reiniciar) variáveis para guardar os valores da esquerda, direira e da operação matemática
    def _reiniciar_valores(self):
        self._esquerda: float | None = None
        self._direita: float | None = None
        self._operador: str | None = None

    def _configurar_operacao(self, operador: str):
        if self._esquerda is None and not validar_numero(self.display.text()):
            return
        if self._esquerda is None:
            self._esquerda = float(self.display.text())
        self._operador = operador
        self.equacao = f'{self._esquerda} {self._operador} ?'
        self.display.clear()
