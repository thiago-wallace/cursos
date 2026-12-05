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

    # adicionar Info(QLabel)
    info = Info()
    window.adicionar_widget(info)

    # adicionar Display(QLineEdit)
    display = Display()
    window.adicionar_widget(display)

    # adicionar GridBotoes(QGridLayout),
    # colocando no GridBotoes a janela, display e info
    grid = GridBotoes(window, display, info)
    window.adicionar_layout(grid)

    # ajustar tamanho da janela de acordo com os elementos, e fixar a janela
    window.fixar_janela()

    window.show()
    app.exec()
