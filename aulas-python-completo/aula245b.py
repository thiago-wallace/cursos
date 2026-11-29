from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import Slot
from PySide6.QtGui import QAction


class JanelaPrincipal(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent=parent)

        self.central_widget = QWidget()
        self.grid_layout = QGridLayout()
        self.botao1 = QPushButton('Botão 1')
        self.botao2 = QPushButton('Botão 2')
        self.botao3 = QPushButton('Botão 3')
        self.botao4 = QPushButton('Botão 4')

        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.grid_layout)
        self.grid_layout.addWidget(self.botao1, 1, 1)
        self.grid_layout.addWidget(self.botao2, 1, 2)
        self.grid_layout.addWidget(self.botao3, 2, 1)
        self.grid_layout.addWidget(self.botao4, 2, 2)

        self.botao1.setStyleSheet('font-size: 48px; color: blue;')
        self.botao2.setStyleSheet('font-size: 48px; color: red;')
        self.botao3.setStyleSheet('font-size: 48px; color: green;')
        self.botao4.setStyleSheet('font-size: 48px; color: orange;')

        self.barra_menu = self.menuBar()
        self.opcao_a = self.barra_menu.addMenu('Ações')
        self.opcao_ax = self.opcao_a.addAction('Escrever X')
        self.opcao_ay = self.opcao_a.addAction('Escrever Y')
        self.opcao_h = self.barra_menu.addMenu('Habilitar')
        self.opcao_hx = self.opcao_h.addAction('Habilitar X')
        self.opcao_hy = self.opcao_h.addAction('Habilitar Y')
        self.opcao_hx.setCheckable(True)
        self.opcao_hy.setCheckable(True)


app = QApplication()
janela = JanelaPrincipal()

janela.show()
app.exec()
