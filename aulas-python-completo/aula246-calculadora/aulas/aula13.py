#  criando um Signal com argumentos

from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton
from PySide6.QtCore import Signal


class Janela(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        self.line_edit = QLineEdit()
        self.line_text = LineText()
        self.botao = QPushButton('Botão')
        self.v_layout.addWidget(self.line_edit)
        self.v_layout.addWidget(self.line_text)
        self.v_layout.addWidget(self.botao)

        self.key_pressed.connect(self.key_action)
        self.line_text.key_pressed.connect(self.key_action)

    key_pressed = Signal(str, str)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        self.key_pressed.emit(__class__.__name__, event.text())
        return super().keyPressEvent(event)

    def key_action(self, classe, tecla):
        print(classe, tecla)


class LineText(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    key_pressed = Signal(str, str)

    def keyPressEvent(self, arg__1: QKeyEvent) -> None:
        print(arg__1)
        self.key_pressed.emit(__class__.__name__, arg__1.text())
        return super().keyPressEvent(arg__1)

    def keyReleaseEvent(self, arg__1: QKeyEvent) -> None:
        print(arg__1)
        return super().keyReleaseEvent(arg__1)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
