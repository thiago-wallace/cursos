from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLayout, QMessageBox, QMenu
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import Slot
from const import ICON_CALC, THEMES, COLORS
from style import tema, aplicar_tema
from func_utils import multiplicar_cor_hex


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

        self.barra_menu()

    def fixar_janela(self) -> None:
        # método para executar apenas no final, para ajustar o tamanho final da janela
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

    # TEMAS E CORES

    def barra_menu(self):
        self.menu = self.menuBar()
        self.menu_temas = self.menu.addMenu('Temas')
        self.menu_cores = self.menu.addMenu('Cores')

        primeira_opcao = True
        for t in THEMES:
            self.opcao_temas = self.menu_temas.addAction(t.title())
            self.opcao_temas.setCheckable(True)
            self.opcao_temas.setChecked(primeira_opcao)
            primeira_opcao = False
            self.opcao_temas.triggered.connect(
                self.executar(self.alterar_tema, t))
            self.opcao_temas.triggered.connect(self.executar(
                self.marcar_desmarcar, self.menu_temas, self.opcao_temas))

        primeira_opcao = True
        for cor in COLORS:
            self.opcao_cores = self.menu_cores.addAction(
                cor.title().replace('_', ' '))
            self.opcao_cores.setCheckable(True)
            self.opcao_cores.setChecked(primeira_opcao)
            primeira_opcao = False
            self.opcao_cores.triggered.connect(
                self.executar(self.alterar_cor, COLORS[cor]))
            self.opcao_cores.triggered.connect(self.executar(
                self.marcar_desmarcar, self.menu_cores, self.opcao_cores))

    def executar(self, funcao, *args, **kwargs):
        @Slot()
        def inner():
            return funcao(*args, **kwargs)
        return inner

    def alterar_tema(self, opcao_tema: str):
        tema['theme'] = opcao_tema
        aplicar_tema()

    def alterar_cor(self, opcao_cor: str):
        tema['custom_colors']['primary'] = opcao_cor
        tema['custom_colors']['[light]']['border'] = opcao_cor
        qss = f"""
            QPushButton[cssClass="specialButton"] {{
                color: #FFFFFF;
                background: {opcao_cor};
            }}
            QPushButton[cssClass="specialButton"]:hover {{
                color: #FFFFFF;
                background: {multiplicar_cor_hex(opcao_cor, 0.8)};
            }}
            QPushButton[cssClass="specialButton"]:pressed {{
                color: #FFFFFF;
                background: {multiplicar_cor_hex(opcao_cor, 0.6)};
            }}
        """
        tema['additional_qss'] = qss
        aplicar_tema()

    def marcar_desmarcar(self, menu: QMenu,  opcao: QAction):
        for action in menu.actions():
            action.setChecked(action == opcao)
