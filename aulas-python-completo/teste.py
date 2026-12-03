from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QMessageBox

app = QApplication()
janela = QMainWindow()
central = QWidget()
v_layout = QVBoxLayout()
janela.setCentralWidget(central)
central.setLayout(v_layout)

botao = QPushButton('Botão')
v_layout.addWidget(botao)

botao.clicked.connect(lambda: print('123'))
botao.clicked.connect(lambda: print('456'))
botao.clicked.connect(lambda: print('789\n'))
botao.clicked.connect(lambda: QMessageBox.information(
    central, 'ola', 'já chega né?!'))


janela.show()
app.exec()
