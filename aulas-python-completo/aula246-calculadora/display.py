from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QLineEdit
from PySide6.QtCore import Qt, Signal
from const import BIG_FONT_SIZE, MARGIN, DISPLAY_WIDTH, DIGIT_BUTTON


class Display(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configurar()

    tecla_enter_pressed = Signal()
    tecla_delete_pressed = Signal()
    tecla_esc_pressed = Signal()
    tecla_numerica_pressed = Signal(str)
    tecla_operador_pressed = Signal(str)
    tecla_inverter_pressed = Signal()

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

    def keyPressEvent(self, evento: QKeyEvent) -> None:
        texto = evento.text().strip()

        # condições:
        # se o usuário digitar Enter, Return ou Igual
        pressionado_enter = evento.text() == '\r' or texto == '='
        # se o usuário digitar Delete, Backspace ou D
        pressionado_delete = evento.key() == Qt.Key.Key_Delete or evento.key(
        ) == Qt.Key.Key_Backspace or evento.key() == Qt.Key.Key_D
        # se o usuário digitar Esc ou C
        pressionado_esc = evento.key() == Qt.Key.Key_Escape or evento.key() == Qt.Key.Key_C
        # se o usuário digitar + - * / ^
        pressionado_operador = evento.key() == Qt.Key.Key_Plus or evento.key() == Qt.Key.Key_Minus or evento.key(
        ) == Qt.Key.Key_Asterisk or evento.key() == Qt.Key.Key_Slash or evento.key() == Qt.Key.Key_Dead_Circumflex
        # se o usuário digitar N
        pressionado_inverter = evento.key() == Qt.Key.Key_N

        if pressionado_enter:
            self.tecla_enter_pressed.emit()
            return evento.ignore()
        if pressionado_delete:
            self.tecla_delete_pressed.emit()
            return evento.ignore()
        if pressionado_esc:
            self.tecla_esc_pressed.emit()
            return evento.ignore()
        if pressionado_operador:
            # se a tecla for cincunflexo, colocar o '^' no texto
            if evento.key() == Qt.Key.Key_Dead_Circumflex:
                texto = '^'
            self.tecla_operador_pressed.emit(texto)
            return evento.ignore()
        if pressionado_inverter:
            self.tecla_inverter_pressed.emit()
            return evento.ignore()

        # se o texto estiver vazio, ignorar e não fazer nada
        if not texto:
            return evento.ignore()
        if texto in DIGIT_BUTTON:
            self.tecla_numerica_pressed.emit(texto)
            return evento.ignore()
