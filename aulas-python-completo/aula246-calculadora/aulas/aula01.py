# QLabel e ajustar tamanho da janela com adjustSize() e setFixedSize()

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando uma Label
        self.label = QLabel('Exemplo')
        # adicionando a label no layout
        self.v_layout.addWidget(self.label)
        # ajustando o tamanho do label
        self.label.setStyleSheet('font-size: 40px; color: red;')

        # ajustar e fixar o tamanho da janela - efetuar apenas no final da montagem da janela
        # ajustando o tamanho da janela de acordo com o layout atual
        self.adjustSize()
        # fixando o tamanho da janela de acordo com o tamanho atual - Forma 1
        self.setFixedSize(self.width(), self.height())
        # fixando o tamanho da janela de acordo com o tamanho atual - Forma 2
        self.setFixedSize(self.size())


app = QApplication()
janela = Janela()
janela.show()
app.exec()
