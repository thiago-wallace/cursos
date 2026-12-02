# gerando vários botões com laço for e configurando uma ação para cada botão

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton
from functools import partial


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando botões com laço for
        for i in range(8):
            nome_botao = f'{i+1}'
            botao = QPushButton(nome_botao)
            self.v_layout.addWidget(botao)
            # configurando uma ação para cada botão
            botao.clicked.connect(partial(self.acao_botao, botao))

    # ação do botão
    def acao_botao(self, botao: QPushButton):
        print(botao.text())


app = QApplication()
janela = Janela()
janela.show()
app.exec()
