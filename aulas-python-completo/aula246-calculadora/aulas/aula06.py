# criando um layou dentro de outro layouy
# exemplo: criando um QGridLayout dentro de um QVBoxLayout

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando um Line Edit e quatro Push Button
        self.line_edit = QLineEdit()
        self.button1 = QPushButton('1')
        self.button2 = QPushButton('2')
        self.v_layout.addWidget(self.line_edit)
        self.v_layout.addWidget(self.button1)
        self.v_layout.addWidget(self.button2)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
