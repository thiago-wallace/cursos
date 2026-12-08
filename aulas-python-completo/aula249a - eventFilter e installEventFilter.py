# eventFilter e installEventFilter
'''
Útil para filtrar um evento ocorrido na tela, sem precisar editar o arquivo .ui

installEventFilter: instalar o eventFilter, da janela, no widget desejado
eventFilter: método que filtra todos os eventos do widget que foi instalado
'''

from PySide6.QtCore import QEvent, QObject
from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QApplication, QMainWindow
from aula249b_ui import Ui_MainWindow
import sys
from typing import cast


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        # instalar o eventFilter, da janela (self) no widget (self.line_nome)
        self.line_nome.installEventFilter(self)

    # método que identifica todos os eventos da janela, já filtrando no widget instalado (self.line_nome)
    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        # verificar se o evento é especificamente de KeyPress
        if event.type() == QEvent.Type.KeyPress:
            # alterar a tipagem de um objeto, salvando a nova tipagem nele mesmo
            # nesse caso, alterando a tipagem de QEvent para QKeyEvent (conforme a condição do if seja true)
            event = cast(QKeyEvent, event)
            print(event)
        return super().eventFilter(watched, event)


app = QApplication(sys.argv)
janela = MainWindow()
janela.show()
app.exec()
