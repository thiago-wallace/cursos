# thread com PySide6
# exemplo fora da aula
# exemplo criando uma classe e herdando de Thread
# obs: é considerado má prática manipular um widget por uma Thread secundária, o correto é manipular os widgets pela Thread principal,
#   e comunicar-se utilizando Signal (conforme do exemplo D em diante)

from PySide6.QtWidgets import QApplication, QWidget
from aula250_ui import Ui_widget
from sys import argv
import time
from threading import Thread


class Janela(QWidget, Ui_widget):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        self.pushButton_1.clicked.connect(self.executar(MinhaThread1))
        self.pushButton_2.clicked.connect(self.executar(MinhaThread2))

    def executar(self, classe):
        def inner():
            thr = classe()
            thr.start()
        return inner


class MinhaThread1(Thread):
    def __init__(self):
        super().__init__()

    def run(self) -> None:
        janela.pushButton_1.setEnabled(False)
        texto = 'T1 ...'
        janela.label_1.setText(texto)
        print(texto)
        for i in range(10):
            time.sleep(1)
            texto = str(i)
            janela.label_1.setText(texto)
            print('T1', texto)
        texto = 'T1 Ok'
        janela.label_1.setText(texto)
        print(texto)
        janela.pushButton_1.setEnabled(True)


class MinhaThread2(Thread):
    def __init__(self):
        super().__init__()

    def run(self) -> None:
        janela.pushButton_2.setEnabled(False)
        texto = 'T2 ...'
        janela.label_2.setText(texto)
        print(texto)
        for i in range(10):
            time.sleep(1)
            texto = str(i)
            janela.label_2.setText(texto)
            print('T2', texto)
        texto = 'T2 Ok'
        janela.label_2.setText(texto)
        print(texto)
        janela.pushButton_2.setEnabled(True)


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()
