# PySide6 com classe e herança
# Exemplo de código, sem utilizar classe

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QGridLayout, QPushButton
from PySide6.QtCore import Slot
from PySide6.QtGui import QAction

app = QApplication()
janela = QMainWindow()
central_widget = QWidget()
grid_layout = QGridLayout()
botao1 = QPushButton('Botão 1')
botao2 = QPushButton('Botão 2')
botao3 = QPushButton('Botão 3')
botao4 = QPushButton('Botão 4')

janela.setCentralWidget(central_widget)
central_widget.setLayout(grid_layout)
grid_layout.addWidget(botao1, 1, 1)
grid_layout.addWidget(botao2, 1, 2)
grid_layout.addWidget(botao3, 2, 1)
grid_layout.addWidget(botao4, 2, 2)

janela.setWindowTitle('Aula 245 A')
botao1.setStyleSheet('font-size: 40px; color: blue')
botao2.setStyleSheet('font-size: 40px; color: red')
botao3.setStyleSheet('font-size: 40px; color: green')
botao4.setStyleSheet('font-size: 40px; color: orange')

barra_menu = janela.menuBar()
opcao_a = barra_menu.addMenu('Ações')
opcao_ax = opcao_a.addAction('Escrever X')
opcao_ay = opcao_a.addAction('Escrever Y')
opcao_h = barra_menu.addMenu('Habilitar')
opcao_hx = opcao_h.addAction('Habilitar X')
opcao_hy = opcao_h.addAction('Habilitar Y')
opcao_hx.setCheckable(True)
opcao_hy.setCheckable(True)

barra_status = janela.statusBar()
barra_status.showMessage('Pronto')


@Slot()
def executar(funcao, *args, **kwargs):
    def inner():
        return funcao(*args, **kwargs)
    return inner


def escrever(mensagem: str):
    barra_status.showMessage(mensagem)
    print(mensagem)


def consultar(op: QAction):
    mensagem = f'{op.text()}: {op.isChecked()}'
    barra_status.showMessage(mensagem)
    print(mensagem)


def mudado_status(status: bool):
    mensagem = f'Alterado para {status}'
    barra_status.showMessage(mensagem)
    print(mensagem)


# Ações

botao1.clicked.connect(executar(escrever, 'Botão 1 clicado'))
botao2.clicked.connect(executar(escrever, 'Botão 2 clicado'))
botao3.clicked.connect(executar(escrever, 'Botão 3 clicado'))
botao4.clicked.connect(executar(escrever, 'Botão 4 clicado'))

opcao_ax.triggered.connect(executar(consultar, opcao_hx))
opcao_ay.triggered.connect(executar(consultar, opcao_hy))

opcao_hx.toggled.connect(mudado_status)
opcao_hy.toggled.connect(mudado_status)


janela.show()
app.exec()
