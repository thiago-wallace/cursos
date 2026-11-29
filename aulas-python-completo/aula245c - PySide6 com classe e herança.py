# PySide6 com classe e herança
# Exemplo de código, utilizando classe e um método para criar o botão já personalizado

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import Slot
from PySide6.QtGui import QAction


class JanelaPrincipal(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.grid_layout = QGridLayout()
        self.botao1 = self.criar_botao('Botão 1', 'blue')
        self.botao2 = self.criar_botao('Botão 2', 'red')
        self.botao3 = self.criar_botao('Botão 3', 'green')
        self.botao4 = self.criar_botao('Botão 4', 'orange')

        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.grid_layout)
        self.grid_layout.addWidget(self.botao1, 1, 1)
        self.grid_layout.addWidget(self.botao2, 1, 2)
        self.grid_layout.addWidget(self.botao3, 2, 1)
        self.grid_layout.addWidget(self.botao4, 2, 2)

        self.setWindowTitle('Aula 245 C')

        self.barra_menu = self.menuBar()
        self.opcao_a = self.barra_menu.addMenu('Ações')
        self.opcao_ax = self.opcao_a.addAction('Escrever X')
        self.opcao_ay = self.opcao_a.addAction('Escrever Y')
        self.opcao_h = self.barra_menu.addMenu('Habilitar')
        self.opcao_hx = self.opcao_h.addAction('Habilitar X')
        self.opcao_hy = self.opcao_h.addAction('Habilitar Y')
        self.opcao_hx.setCheckable(True)
        self.opcao_hy.setCheckable(True)

        self.barra_status = self.statusBar()
        self.barra_status.showMessage('Pronto')

        # Ações

        self.botao1.clicked.connect(
            self.executar(self.escrever, 'Botão 1 clicado'))
        self.botao2.clicked.connect(
            self.executar(self.escrever, 'Botão 2 clicado'))
        self.botao3.clicked.connect(
            self.executar(self.escrever, 'Botão 3 clicado'))
        self.botao4.clicked.connect(
            self.executar(self.escrever, 'Botão 4 clicado'))

        self.opcao_ax.triggered.connect(
            self.executar(self.consultar, self.opcao_hx))
        self.opcao_ay.triggered.connect(
            self.executar(self.consultar, self.opcao_hy))

        self.opcao_hx.toggled.connect(self.mudado_status)
        self.opcao_hy.toggled.connect(self.mudado_status)

    @Slot()
    def executar(self, funcao, *args, **kwargs):
        def inner():
            return funcao(*args, **kwargs)
        return inner

    def escrever(self, mensagem: str):
        self.barra_status.showMessage(mensagem)
        print(mensagem)

    def consultar(self, op: QAction):
        mensagem = f'{op.text()}: {op.isChecked()}'
        self.barra_status.showMessage(mensagem)
        print(mensagem)

    def mudado_status(self, status: bool):
        mensagem = f'Alterado para: {status}'
        self.barra_status.showMessage(mensagem)
        print(mensagem)

    def criar_botao(self, texto: str, cor: str) -> QPushButton:
        bt = QPushButton(texto)
        qss = f'font-size: 36px; color: {cor};'
        bt.setStyleSheet(qss)
        return bt


app = QApplication()
janela = JanelaPrincipal()

janela.show()
app.exec()
