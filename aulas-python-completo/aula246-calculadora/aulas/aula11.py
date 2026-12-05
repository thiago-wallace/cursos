# evento do teclado no QMainWindow e no LineEdit - keyPressEvent


from PySide6.QtGui import QKeyEvent
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox
from PySide6.QtCore import Qt


class Janela(QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando um LineEdit da classe original
        self.line_edit = QLineEdit()
        self.v_layout.addWidget(self.line_edit)

        # criando um LineText(LineEdit) da classe criada abaixo
        self.line_text = LineText()
        self.v_layout.addWidget(self.line_text)

        # criando um botão (apenas como exemplo, sem ação configurada)
        self.botao = QPushButton('Botão')
        self.v_layout.addWidget(self.botao)

    # sobrescrevendo o método keyPressEvent da classe Janela(QMainWindow), para interceptar as teclas, e alterar o comportamento caso necessário
    def keyPressEvent(self, event: QKeyEvent) -> None:
        # adicionado print para exibir o evento capturado
        print(self.__class__, event)
        # ao pressionar Enter (ou Return) nesta Janela, será exibido um popup
        if event.key() == Qt.Key.Key_Enter or event.key() == Qt.Key.Key_Return:
            QMessageBox.information(
                None, 'Aula 12', 'Você pressionou Enter, detectado na classe Janela')
        # ao pressionar J nesta Janela, será exibido um popup
        if event.text() == 'j':
            QMessageBox.information(
                None, 'Aula 12', 'Você pressionou "j", detectado na classe Janela')
        return super().keyPressEvent(event)


class LineText(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    # sobrescrevendo o método keyPressEvent da classe LineText(QLineEdit), para interceptar as teclas, e alterar o comportamento caso necessário
    def keyPressEvent(self, event: QKeyEvent) -> None:
        # adicionado print para exibir o evento capturado
        print(self.__class__, event)
        # ao pressionar Delete (ou Backspace) nesta LineText, será exibido um popup
        if event.key() == Qt.Key.Key_Delete or event.key() == Qt.Key.Key_Backspace:
            QMessageBox.information(
                None, 'Aula 12', 'Você pressionou Delete, detectado na classe LineText')
        # ao pressionar L nesta Janela, será exibido um popup
        if event.text() == 'l':
            QMessageBox.information(
                None, 'Aula 12', 'Você pressionou "l", detectado na classe LineText')
        return super().keyPressEvent(event)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
