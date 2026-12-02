# criando um layout dentro de outro layout
# exemplo: criando um QGridLayout dentro de um QVBoxLayout

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QGridLayout, QLineEdit, QPushButton


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando um Line Edit e seis Push Button
        self.line_edit = QLineEdit()
        self.button1 = QPushButton('1')
        self.button2 = QPushButton('2')
        self.button3 = QPushButton('3')
        self.button4 = QPushButton('4')
        self.button5 = QPushButton('5')
        self.button6 = QPushButton('6')

        # adicionando apenas o Line Edit no VBoxLayout
        self.v_layout.addWidget(self.line_edit)

        # criando um GridLayout dentro do VBoxLayout
        self.grid_layout = QGridLayout()
        self.v_layout.addLayout(self.grid_layout)

        # adicionando os seis Push Button no GridLayout
        self.grid_layout.addWidget(self.button1, 0, 0)
        self.grid_layout.addWidget(self.button2, 0, 1)
        self.grid_layout.addWidget(self.button3, 0, 2)
        self.grid_layout.addWidget(self.button4, 1, 0)
        self.grid_layout.addWidget(self.button5, 1, 1)
        self.grid_layout.addWidget(self.button6, 1, 2)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
