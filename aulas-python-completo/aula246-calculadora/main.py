from PySide6.QtWidgets import QApplication
from main_window import JanelaPrincipal
from display import Display
from info import Info
from style import aplicar_tema

if __name__ == '__main__':
    app = QApplication()
    window = JanelaPrincipal()

    # aplicar tema
    aplicar_tema()

    info = Info('2.0 ^ 10.0 = 1024.0')
    window.adicionar_widget(info)

    display = Display()
    window.adicionar_widget(display)

    window.fixar_janela()
    window.show()
    app.exec()
