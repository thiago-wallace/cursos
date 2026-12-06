from PySide6.QtWidgets import QPushButton, QGridLayout
from PySide6.QtCore import Slot
from decimal import Decimal, InvalidOperation, Overflow
from const import BUTTON_SIZE, MEDIUM_FONT_SIZE, DIGIT_BUTTON
from display import Display
from func_utils import validar_numero
from info import Info
from main_window import JanelaPrincipal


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
    def __init__(self, janela: JanelaPrincipal, display: Display, info: Info, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # trazendo a janela, o display e o info para esta classe, para os botões terem acesso ao display, info e janela
        self.janela = janela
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
            ['0', '.', 'N', '='],
        ]
        # criar os botões
        self._adicionar_botoes()

        # ações para os eventos do teclado
        self.display.tecla_enter_pressed.connect(self._efetuar_conta)
        self.display.tecla_delete_pressed.connect(self.display.backspace)
        self.display.tecla_esc_pressed.connect(self._limpar)
        self.display.tecla_numerica_pressed.connect(self._digitar_display)
        self.display.tecla_operador_pressed.connect(self._configurar_operacao)
        self.display.tecla_inverter_pressed.connect(self._inverter_sinal)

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
                    # adicionando o botão no layout
                    self.addWidget(botao, i, j)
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
                            self._digitar_display, botao.text())
                    botao.clicked.connect(slot_botao)
                    # configurado uma segunda ação para todos os botões:
                    # sempre que um botão for clicado, o focus volta para o display
                    botao.clicked.connect(self.display.setFocus)

    def _executar(self, metodo, *args, **kwargs):
        @Slot()
        def inner_slot():
            return metodo(*args, **kwargs)
        return inner_slot

    @Slot()
    def _digitar_display(self, digito_botao: str) -> None:
        # atualizando o display com o dígito novo (sem aplicar ainda no display)
        display_atual = self.display.text() + digito_botao
        # apenar se o conteúdo atual do display for um número válido, aplicar no display
        if validar_numero(display_atual):
            self.display.setText(display_atual)

    def _acao_especial(self, botao: Botao):
        if botao.text() == 'C':
            self._limpar()

        if botao.text() in '+-*/^':
            self._configurar_operacao(botao.text())

        if botao.text() == '=':
            self._efetuar_conta()

        if botao.text() == '<':
            self.display.backspace()

        if botao.text() == 'N':
            self._inverter_sinal()

    @Slot()
    def _limpar(self):
        self.display.clear()
        self._reiniciar_valores()
        self.equacao = ''

    # iniciar (ou reiniciar) variáveis para guardar os valores da esquerda, direira e da operação matemática
    def _reiniciar_valores(self):
        self._esquerda: Decimal | None = None
        self._direita: Decimal | None = None
        self._operador: str | None = None

    @Slot()
    def _configurar_operacao(self, operador: str):
        # coletar valor do display, e depois limpar o display
        texto_display = self.display.text()
        self.display.clear()
        # validar se o valor da esquerda está vazio e se o valor do display é inválido
        if self._esquerda is None and not validar_numero(texto_display):
            return
        # validar apenas se o valor da esquerda está vazio
        # caso sim: passar o valor do display para o valor da esquerda
        # caso não: manter o valor da esquerda como está (mesmo se tiver outro valor no display)
        if self._esquerda is None:
            self._esquerda = Decimal(texto_display)
        # coletar o operador
        self._operador = operador
        # configurar o valor da esquerda e o operador na equação
        self.equacao = f'{self._esquerda} {self._operador} ???'

    @Slot()
    def _efetuar_conta(self):
        # coletar valor do display, e depois limpar o display
        texto_display = self.display.text()
        self.display.clear()
        # validar se o valor do display é inválido ou se o valor da esquerda está vazio
        if not validar_numero(texto_display) or self._esquerda is None:
            return
        # passar o valor do display para o valor da direita
        self._direita = Decimal(texto_display)
        # configurar o valor da esquerda, o operador e o valor da direita na equação
        self.equacao = f'{self._esquerda} {self._operador} {self._direita}'
        try:
            # se a operação for potência, fazer a conta pelo método math.pow
            if '^' in self.equacao:
                resultado = self._esquerda ** self._direita
            # se for outras operações, fazer a conta pelo método eval, passando a equação no parâmetro
            else:
                equacao_decimal = f'Decimal("{self._esquerda}") {self._operador} Decimal("{self._direita}")'
                resultado = eval(equacao_decimal)
            resposta = f'{self.equacao} = {resultado}'
            # caso a resposta seja muito grande, a ponto de ultrapassar o tamanho da Info:
            if len(resposta) > 36:
                # se o resultado for menor ou igual a 10 elevado a 9
                if resultado <= 10 ** 9:
                    # será exibido a equação com o resultado arredondado em 10 casas decimais
                    resposta = f'{self.equacao} = {resultado:.9f}'
                # se o resultado for maior que 10 elevado a 9
                else:
                    # será exibido apenas o resultado sem a equação
                    resposta = f'={resultado}'
        except ZeroDivisionError:
            # exceção caso tenha divisão por zero (que não existe)
            resultado = Decimal(0)
            resposta = f'{self.equacao} = 🚫'
            self.caixa_mensagem('Não existe divisão por zero')
        except Overflow:
            # exceção caso o valor do resultado seja muito grande, a ponto de esgotar a memória RAM
            resultado = Decimal(0)
            resposta = f'{self.equacao} = ❓'
            self.caixa_mensagem(
                'Cálculo abortado', 'Cálculo pode ultrapassar a capacidade da memória')
        except InvalidOperation:
            # exceção para operações inválidas, como 0 ^ 0 e 0 / 0
            resultado = Decimal(0)
            resposta = f'{self.equacao} = ❓'
            self.caixa_mensagem('Operação inválida')
        # exibir equação e o resultado no info e no console
        self.info.setText(resposta)
        print(resposta)
        # passando o resultado para ser o novo valor da esquerda, preparando para a próxima conta
        self._esquerda = Decimal(resultado)
        self._direita = None

    def caixa_mensagem(self, msg_principal: str, msg_informativa: str | None = None):
        msg_box = self.janela.gerar_caixa_mensagem()
        msg_box.setIcon(msg_box.Icon.Critical)
        msg_box.setWindowTitle(self.janela.windowTitle())
        msg_box.setText(msg_principal)
        if msg_informativa is not None:
            msg_box.setInformativeText(msg_informativa)
        msg_box.exec()

    @Slot()
    def _inverter_sinal(self):
        # método para inverter o sinal do número que está no display,
        # de negativo para positivo ou vice-versa
        texto = self.display.text()
        if not validar_numero(texto):
            return
        numero = Decimal(texto) * -1
        self.display.setText(str(numero))
