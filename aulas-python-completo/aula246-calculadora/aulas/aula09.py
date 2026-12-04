# QMessageBox

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QMessageBox


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # configurando o título e a mensagem da message box
        self.setWindowTitle('Aula 09')
        self.mensagem = 'Olá mundo'

        # gerando 7 botões e configurando na ação, o nome da função com o hasattr e getattr
        for i in range(1, 8):
            botao = QPushButton(f'Message Box {i}')
            self.v_layout.addWidget(botao)
            nome_funcao = f'msg_box_{i}'
            if hasattr(self, nome_funcao):
                botao.clicked.connect(getattr(self, nome_funcao))

    # Forma 1: usando direto o QMessageBox
    def msg_box_1(self):
        QMessageBox.information(self, self.windowTitle(), self.mensagem)

    # Forma 2: criando um QMessageBox, configurando e executando
    def msg_box_2(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Information)
        msg_box.setWindowTitle(self.windowTitle())
        msg_box.setText(self.mensagem)
        msg_box.exec()

    # Forma 3: criando um QMessageBox já com a configuração e executando
    def msg_box_3(self):
        msg_box = QMessageBox(
            QMessageBox.Icon.Information,
            self.windowTitle(),
            self.mensagem
        )
        msg_box.exec()

    # Icone alterado para Warning (Triângulo amarelo)
    def msg_box_4(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Warning)
        msg_box.setWindowTitle(self.windowTitle())
        msg_box.setText(self.mensagem)
        msg_box.exec()

    # Icone alterado para Question (Interrogação)
    def msg_box_5(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setWindowTitle(self.windowTitle())
        msg_box.setText(self.mensagem)
        msg_box.exec()

    # Icone alterado para Critical (X vermelho)
    def msg_box_6(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Critical)
        msg_box.setWindowTitle(self.windowTitle())
        msg_box.setText(self.mensagem)
        msg_box.exec()

    # Sem Icone
    def msg_box_7(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.NoIcon)
        msg_box.setWindowTitle(self.windowTitle())
        msg_box.setText(self.mensagem)
        msg_box.exec()


app = QApplication()
janela = Janela()
janela.show()
app.exec()
