# continuidade da aula06, criando vários botões de forma automática
# ex: botões de uma calculadora

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QGridLayout, QLineEdit, QPushButton


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        self.line_edit = QLineEdit()
        self.v_layout.addWidget(self.line_edit)

        # criando um GridLayout dentro do VBoxLayout
        self.grid_layout = QGridLayout()
        self.v_layout.addLayout(self.grid_layout)

        # gerar botões
        self.gerar_botoes()

    def gerar_botoes(self):
        # mascara para mapear os botões da calculadora
        mascara = [
            ['C', '<', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '.', '%', '='],
        ]
        # percorrendo as listas da mascara
        for i, linha in enumerate(mascara):
            for j, texto_botao in enumerate(linha):
                # criar um botão para aquela linha e coluna conforme máscara
                botao = QPushButton(texto_botao)
                # adicionar o botão no QGridLayout, posicionando ele igual na máscara
                self.grid_layout.addWidget(botao, i, j)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
