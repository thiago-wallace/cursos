# QMessageBox com texto descritivo, botões e retorno

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QMessageBox


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        self.mensagem_principal = 'Escolha uma das opções abaixo:'
        self.mensagem_informativa = 'Este é um exemplo de uma caixa de mesagem com botões de escolha'

        botao_1 = QPushButton(f'Message Box 1')
        self.v_layout.addWidget(botao_1)
        botao_1.clicked.connect(self.abrir_msg_box_1)

        botao_2 = QPushButton(f'Message Box 2')
        self.v_layout.addWidget(botao_2)
        botao_2.clicked.connect(self.abrir_msg_box_2)

    def abrir_msg_box_1(self):
        # criando a message box a partir de um modelo
        msg_box = self.modelo_msg_box('Caixa 1')

        # configurando os botões
        msg_box.setStandardButtons(
            msg_box.StandardButton.Ok |
            msg_box.StandardButton.Apply |
            msg_box.StandardButton.Cancel
        )
        # Opcional: Renomear os botões
        msg_box.button(msg_box.StandardButton.Apply).setText('Aplicar')
        msg_box.button(msg_box.StandardButton.Cancel).setText('Cancelar')

        # Executar a messge box, recebendo a resposta dada pelo usuário
        resposta = msg_box.exec()
        self.resposta_msg_box(msg_box, resposta)

    def abrir_msg_box_2(self):
        # criando a message box a partir de um modelo
        msg_box = self.modelo_msg_box('Caixa 2')

        # configurando os botões e renomeando (Caso seja necessário renomear)
        msg_box.addButton(msg_box.StandardButton.Ok)
        msg_box.addButton(msg_box.StandardButton.Apply).setText('Aplicar')
        msg_box.addButton(msg_box.StandardButton.Cancel).setText('Cancelar')

        # Executar a messge box, recebendo a resposta dada pelo usuário
        resposta = msg_box.exec()
        self.resposta_msg_box(msg_box, resposta)

    def modelo_msg_box(self, titulo: str) -> QMessageBox:
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setWindowTitle(titulo)
        msg_box.setText(self.mensagem_principal)
        msg_box.setInformativeText(self.mensagem_informativa)
        return msg_box

    def resposta_msg_box(self, msg_box: QMessageBox, resposta: int):
        # Checar qual a resposta do usuário
        if resposta == msg_box.StandardButton.Ok:
            print(f'Na {msg_box.windowTitle()}, você clicou em ok')
        elif resposta == msg_box.StandardButton.Apply:
            print(f'Na {msg_box.windowTitle()}, você clicou em aplicar')
        if resposta == msg_box.StandardButton.Cancel:
            print(f'Na {msg_box.windowTitle()}, você clicou em cancelar')


app = QApplication()
janela = Janela()
janela.show()
app.exec()
