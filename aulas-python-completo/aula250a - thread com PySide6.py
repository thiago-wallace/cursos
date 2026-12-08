# thread com PySide6

from PySide6.QtWidgets import QApplication, QWidget
from aula250b_ui import Ui_widget
from sys import argv


class Janela(QWidget, Ui_widget):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()
