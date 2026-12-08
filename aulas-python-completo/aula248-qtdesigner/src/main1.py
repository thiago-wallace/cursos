# qt-designer
'''
- abrir o app via executável:
Linux: venv/lib/python3.14/site-packages/PySide6/designer

- abrir o app via comando (com a venv ativa no terminal):
pyside6-designer

- alternativas para baixar o qt-designer separadamente (não oficial)
Windows e MAC: https://build-system.fman.io/qt-designer-download
Linux (Flatpak): https://flathub.org/pt/apps/io.qt.Designer
Obs: No KDE-Plasma, o qt-designer já vem instalado por padrão junto com o qt, como dependência do plasma
abrir o app via comando: designer6 (Arch Linux com KDE Plasma)

# após criar a janela no qt-designer e salvar o arquivo .ui (exemplo: window.ui), poderemos converter
    este arquivo .ui em .py com o seguinte comando:
pyside6-uic arquivo.ui -o arquivo.py    

# exemplo:
pyside6-uic aula248-qtdesigner/ui/window.ui -o aula248-qtdesigner/src/window.py

'''

from PySide6.QtWidgets import QApplication, QMainWindow
from window import Ui_MainWindow


# utilizar o arquivo UI - Forma 1: com classe
class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        self.botao_enviar.clicked.connect(self.enviar)

    def enviar(self):
        nome = self.line_nome.text()
        self.label_app.setText(nome)


app = QApplication()
janela = MainWindow()
janela.show()
app.exec()
