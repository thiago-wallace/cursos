from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLayout, QMessageBox
from PySide6.QtGui import QIcon
from const import ICON_CALC


class JanelaPrincipal(QMainWindow):
    def __init__(self, parent: QWidget | None = None, *args, **kwargs) -> None:
        super().__init__(parent, *args, **kwargs)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        self.setWindowTitle('Calculadora')
        self.logo = QIcon(str(ICON_CALC))
        self.setWindowIcon(self.logo)

    # método para executar apenas no final, para ajustar o tamanho final da janela
    def fixar_janela(self) -> None:
        # adaptar o tamanho da janela de acordo com os labels atualmente
        self.adjustSize()
        # fixar o tamanho da janela com o tamanho atual (Impossibilitando redimensionar ou maxizar)
        self.setFixedSize(self.size())

    def adicionar_widget(self, widget: QWidget) -> None:
        self.v_layout.addWidget(widget)

    def adicionar_layout(self, layout: QLayout) -> None:
        self.v_layout.addLayout(layout)

    def gerar_caixa_mensagem(self):
        return QMessageBox(self)
