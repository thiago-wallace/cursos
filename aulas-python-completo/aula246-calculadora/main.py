from PySide6.QtWidgets import QApplication
from main_window import JanelaPrincipal
from display import Display
from info import Info
from style import aplicar_tema
from button import GridBotoes

if __name__ == '__main__':
    app = QApplication()
    window = JanelaPrincipal()

    # aplicar tema
    aplicar_tema()

    info = Info()
    window.adicionar_widget(info)

    display = Display()
    window.adicionar_widget(display)

    grid = GridBotoes(window, display, info)
    window.adicionar_layout(grid)

    window.fixar_janela()
    window.show()
    app.exec()
