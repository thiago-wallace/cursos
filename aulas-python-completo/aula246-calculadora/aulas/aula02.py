# configurando o título e o ícone da janela com QIcon

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
from PySide6.QtGui import QIcon
from pathlib import Path


class Janela(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.central_widget = QWidget()
        self.v_layout = QVBoxLayout()
        self.setCentralWidget(self.central_widget)
        self.central_widget.setLayout(self.v_layout)

        # configurando título da janela
        self.setWindowTitle('Exemplo')

        # configurando o caminho do ícone à ser utilizado
        ARQUIVO_ICON = Path(__file__).parent.parent / 'files' / 'logo_calc.png'

        # criando o ícone com o QIcon e o caminho do arquivo
        # obs: o QIcon não aceita o caminho como Path, será necessário converter para string
        icon_string = str(ARQUIVO_ICON)
        icon = QIcon(icon_string)

        # configurar o ícone na janela
        self.setWindowIcon(icon)

        # obs: dependendo do sistema operacional, talvez seja necessário configurar o ícone no QApplication (fora desta classe)


app = QApplication()
janela = Janela()
janela.show()
app.exec()
