# thread com PySide6
# exemplo das aulas 387, 388 do curso da Udemy
# exemplo usando QObject e QThread do PySide6 - criando Worker com Signal

from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Slot, QObject, Signal, QThread
from aula250_ui import Ui_widget
from sys import argv
import time


class Worker1(QObject):
    iniciado = Signal(str)
    progresso = Signal(str)
    finalizado = Signal(str)

    @Slot()
    def trabalho(self):
        self.iniciado.emit('...')
        for i in range(10):
            time.sleep(1)
            texto = str(i)
            self.progresso.emit(texto)
        texto = 'Ok'
        self.finalizado.emit('Ok')


class Janela(QWidget, Ui_widget):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        self.pushButton_1.clicked.connect(self.trabalho1)
        self.pushButton_2.clicked.connect(self.trabalho2)

    @Slot()
    def trabalho1(self):
        self.worker1 = Worker1()
        self.thread1 = QThread()

        wor = self.worker1
        thr = self.thread1

        wor.moveToThread(thr)

        thr.started.connect(wor.trabalho)
        wor.finalizado.connect(thr.quit)
        wor.finalizado.connect(wor.deleteLater)
        thr.finished.connect(thr.deleteLater)

        wor.iniciado.connect(self.print_trabalho1)
        wor.progresso.connect(self.print_trabalho1)
        wor.finalizado.connect(self.print_trabalho1)

        thr.start()

    def print_trabalho1(self, texto):
        texto = 'T1 ' + texto
        print(texto)
        self.label_1.setText(texto)

    def trabalho2(self):
        ...


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()
