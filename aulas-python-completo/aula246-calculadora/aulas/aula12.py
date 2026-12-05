#  criando um Signal e um Event com Slot, ao pressionar a letra K

from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton
from PySide6.QtCore import Qt, Signal


class Janela(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        self.contador_k = 0
        self.contador_enter = 0

        self.pressionadoK.connect(self.contar_tecla_k)
        self.pressionadoEnter.connect(self.contar_tecla_enter)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        if event.key() == Qt.Key.Key_K:
            self.pressionadoK.emit()
        if event.text() == '\r':
            self.pressionadoEnter.emit()
        return super().keyPressEvent(event)

    def contar_tecla_k(self):
        self.contador_k += 1
        print('Você pressionou K {} vez(es)'.format(self.contador_k))

    def contar_tecla_enter(self):
        self.contador_enter += 1
        print('Você pressionou Enter {} vez(es)'.format(self.contador_enter))

    pressionadoK = Signal()
    pressionadoEnter = Signal()


app = QApplication()
janela = Janela()
janela.show()
app.exec()
