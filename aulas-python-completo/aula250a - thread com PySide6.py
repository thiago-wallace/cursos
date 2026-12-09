# thread com PySide6
# exemplo sem thread

from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Slot
from aula250_ui import Ui_widget
from sys import argv
import time


class Janela(QWidget, Ui_widget):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        self.pushButton_1.clicked.connect(self.trabalho1)
        self.pushButton_2.clicked.connect(self.trabalho2)

    @Slot()
    def trabalho1(self):
        self.pushButton_1.setEnabled(False)
        texto = 'T1 ...'
        self.label_1.setText(texto)
        print(texto)
        for i in range(10):
            time.sleep(1)
            texto = str(i)
            self.label_1.setText(texto)
            print('T1', texto)
        texto = 'T1 Ok'
        self.label_1.setText(texto)
        print(texto)
        self.pushButton_1.setEnabled(True)

    @Slot()
    def trabalho2(self):
        self.pushButton_2.setEnabled(False)
        texto = 'T2 ...'
        self.label_2.setText(texto)
        print(texto)
        for i in range(10):
            time.sleep(1)
            texto = str(i)
            self.label_2.setText(texto)
            print('T2', texto)
        texto = 'T2 Ok'
        self.label_2.setText(texto)
        print(texto)
        self.pushButton_2.setEnabled(True)


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()
