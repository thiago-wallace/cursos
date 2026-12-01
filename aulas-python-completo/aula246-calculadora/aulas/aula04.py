# temas com Dark Theme
'''
QSS - Estilos do QT for Python:
https://doc.qt.io/qtforpython/tutorials/basictutorial/widgetstyling.html

Dark Theme:
Atualmente funciona até o Python 3.11: https://pypi.org/project/pyqtdarktheme/
Fork para versão novas do Python: https://pypi.org/project/PyQtDarkTheme-fork/

Documentação Dark Theme:
https://pyqtdarktheme.readthedocs.io/
https://pyqtdarktheme.readthedocs.io/en/latest/how_to_use.html
https://pyqtdarktheme.readthedocs.io/en/latest/reference/theme_color.html

Alternativa (Caso necessário) - Dark Style:
https://pypi.org/project/QDarkStyle/
https://qdarkstylesheet.readthedocs.io/
'''

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton
import qdarktheme


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # criando um Line Edit e adicionando no layout
        self.line = QLineEdit('Exemplo')
        self.v_layout.addWidget(self.line)

        # criando dois Push Button e adicionando no layout
        self.button1 = QPushButton('Botão 1')
        self.button2 = QPushButton('Botão 2')
        self.v_layout.addWidget(self.button1)
        self.v_layout.addWidget(self.button2)

        # definindo a propriedade do button2 para receber código QSS
        self.button2.setProperty('cssClass', 'specialButton')


# Tema Padrão - com dark, esquinas arredondadas, sem cores customizadas e sem código QSS
def tema_padrao():
    qdarktheme.setup_theme()


# Tema Personalizado
def tema_personalizado():
    qdarktheme.setup_theme(
        'dark',
        'sharp',
        {
            '[dark]': {'primary': '#CC6600'},
            '[light]': {'primary': '#CC6600'},
        }
    )


# Tema Personalizado com argumentos nomeados e QSS
def tema_qss():
    cor_base = '#0066CC'
    cor_escuro_1 = "#0055AA"
    cor_escuro_2 = "#004488"
    cor_fonte = '#FFFFFF'

    # QPushButton[cssClass="specialButton"]: Significa que, todo o widget QPushButton (ou herdeiro do
    # mesmo) que tenha no Property cssClass o valor specialButton, irá receber esse configuração qss.
    qss = f"""
        QPushButton[cssClass="specialButton"] {{
            color: {cor_fonte};
            background: {cor_base};
        }}
        QPushButton[cssClass="specialButton"]:hover {{
            color: {cor_fonte};
            background: {cor_escuro_1};
        }}
        QPushButton[cssClass="specialButton"]:pressed {{
            color: {cor_fonte};
            background: {cor_escuro_2};
        }}
    """

    qdarktheme.setup_theme(
        theme='dark',
        corner_shape='sharp',
        custom_colors={
            '[dark]': {'primary': '#CC6600'},
            '[light]': {'primary': '#CC6600'},
        },
        additional_qss=qss
    )


app = QApplication()

# aplicando tema (O tema deve ser aplicado após criar o QApplication, ou antes de executar o QApplication)
tema_qss()

janela = Janela()
janela.show()
app.exec()
