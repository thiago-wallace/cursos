# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_app = QLabel(self.centralwidget)
        self.label_app.setObjectName(u"label_app")
        font = QFont()
        font.setPointSize(40)
        self.label_app.setFont(font)
        self.label_app.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.label_app, 0, 0, 1, 1)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label_nome = QLabel(self.centralwidget)
        self.label_nome.setObjectName(u"label_nome")
        font1 = QFont()
        font1.setPointSize(30)
        self.label_nome.setFont(font1)

        self.gridLayout_2.addWidget(self.label_nome, 0, 0, 1, 1)

        self.line_nome = QLineEdit(self.centralwidget)
        self.line_nome.setObjectName(u"line_nome")
        self.line_nome.setFont(font1)

        self.gridLayout_2.addWidget(self.line_nome, 0, 1, 1, 1)

        self.botao_enviar = QPushButton(self.centralwidget)
        self.botao_enviar.setObjectName(u"botao_enviar")
        self.botao_enviar.setFont(font1)

        self.gridLayout_2.addWidget(self.botao_enviar, 0, 2, 1, 1)


        self.gridLayout.addLayout(self.gridLayout_2, 1, 0, 1, 1)


        self.horizontalLayout.addLayout(self.gridLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_app.setText(QCoreApplication.translate("MainWindow", u"Meu App", None))
        self.label_nome.setText(QCoreApplication.translate("MainWindow", u"Seu nome:", None))
        self.line_nome.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Digite seu nome", None))
        self.botao_enviar.setText(QCoreApplication.translate("MainWindow", u"Enviar", None))
    # retranslateUi

