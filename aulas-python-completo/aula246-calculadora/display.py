from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QLineEdit
from PySide6.QtCore import Qt, Signal
from const import BIG_FONT_SIZE, MARGIN, DISPLAY_WIDTH


class Display(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configurar()

    tecla_enter_pressed = Signal()
    tecla_delete_pressed = Signal()
    tecla_esc_pressed = Signal()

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
        # self.setReadOnly(True)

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
        if pressionado_enter:
            self.tecla_enter_pressed.emit()
            return evento.ignore()
        if pressionado_delete:
            self.tecla_delete_pressed.emit()
            return evento.ignore()
        if pressionado_esc:
            self.tecla_esc_pressed.emit()
            return evento.ignore()

        if not texto:
            return evento.ignore()
        print(f'{texto=}')
