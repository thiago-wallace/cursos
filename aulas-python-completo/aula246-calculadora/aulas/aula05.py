# Formatando um botão usando setFont (Aplicável para outros Widgets)

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando dois Push Button e adicionando no layout
        self.button1 = QPushButton('Botão 1')
        self.button2 = QPushButton('Botão 2')
        self.v_layout.addWidget(self.button1)
        self.v_layout.addWidget(self.button2)

        # configurando um tamanho mínimo
        self.button1.setMinimumSize(100, 100)
        self.button2.setMinimumSize(100, 100)

        # formatando a fonte do button1 com qss
        self.button1.setStyleSheet('font-size: 40px; color: blue;')

        # formatando o button2 com setFont
        # coletando formatação atual
        fonte = self.button2.font()
        # configurando o tamanho da fonte em px, e configurando em negrito
        fonte.setPixelSize(40)
        fonte.setBold(True)
        # aplicando a formatação
        self.button2.setFont(fonte)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
