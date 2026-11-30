# caixa de texto de uma linha QLineEdit

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit
from PySide6.QtCore import Qt


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando um Line Edit e adicionando no layout
        self.line1 = QLineEdit()
        self.v_layout.addWidget(self.line1)

        # criando um Line Edit já com texto e adicionando no layout
        self.line2 = QLineEdit('Exemplo')
        self.v_layout.addWidget(self.line2)

        # alterando o tamanho da fonte
        self.line1.setStyleSheet('font-size: 40px;')
        self.line2.setStyleSheet('font-size: 40px;')

        # alterando a altura mínima da caixa
        self.line1.setMinimumHeight(80)
        self.line2.setMinimumHeight(80)

        # alterando a largura mínima da caixa
        self.line1.setMinimumWidth(400)
        self.line2.setMinimumWidth(400)

        # configurando a margem (esquerda, cima, direita, baixo)
        self.line1.setTextMargins(10, 10, 10, 10)
        self.line2.setTextMargins(5, 5, 5, 5)

        # configurando o alinhamento do texto - necessário Qt.AlignmentFlag
        self.line1.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.line2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # adicionando Place Holder no line1
        self.line1.setPlaceholderText('Digite aqui')


app = QApplication()
janela = Janela()
janela.show()
app.exec()
