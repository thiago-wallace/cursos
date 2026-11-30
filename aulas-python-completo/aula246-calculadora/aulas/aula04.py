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

        # criando um Push Button e adicionando no layout
        self.button = QPushButton('Botão')
        self.v_layout.addWidget(self.button)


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
    cor_escuro_1 = cor_base + 'C0'
    cor_escuro_2 = cor_base + '80'

    qss = f"""
        PushButton[cssClass="specialButton"] {{
            color: #fff;
            background: {cor_base};
        }}
        PushButton[cssClass="specialButton"]:hover {{
            color: #fff;
            background: {cor_escuro_1};
        }}
        PushButton[cssClass="specialButton"]:pressed {{
            color: #fff;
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
tema_personalizado()

janela = Janela()
janela.show()
app.exec()
