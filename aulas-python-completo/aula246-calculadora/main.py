from PySide6.QtWidgets import QApplication
from main_window import JanelaPrincipal
from display import Display

if __name__ == '__main__':
    app = QApplication()
    window = JanelaPrincipal()

    display = Display()
    window.adicionar_widget(display)

    window.fixar_janela()
    window.show()
    app.exec()
