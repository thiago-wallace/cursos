from PySide6.QtWidgets import QLabel, QWidget
from PySide6.QtCore import Qt
from const import SMALL_FONT_SIZE


class Info(QLabel):
    def __init__(self, texto: str = '', parent: QWidget | None = None) -> None:
        super().__init__(text=texto, parent=parent)
        self.configurar()

    def configurar(self) -> None:
        self.setStyleSheet(f'font-size: {SMALL_FONT_SIZE}px;')
        self.setAlignment(Qt.AlignmentFlag.AlignRight)
