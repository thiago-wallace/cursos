# thread com PySide6
# exemplo das aulas 387, 388 do curso da Udemy
# exemplo usando QObject e QThread do PySide6 - criando Worker com Signal


from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtCore import Slot, QObject, QThread, Signal
from aula250_ui import Ui_widget
from sys import argv
import time


# criando um Worker, herdando de QObject
class Worker(QObject):
    # criando 3 signals: de inicio, progresso e fim
    iniciado = Signal(str)
    progresso = Signal(str)
    finalizado = Signal(str)

    # método que será executada pela Thread/Worker e consumirá tempo. Ao invés de passar valores diretamente na label ou no print, esse valores
    #   serão passados emitindo o sinal criado anteriormente. Esse sinal será detectado na classe Janela
    def trabalho(self):
        self.iniciado.emit('...')
        for i in range(10):
            time.sleep(1)
            self.progresso.emit(str(i))
        self.finalizado.emit('Ok')


class Janela(QWidget, Ui_widget):
    def __init__(self, *args):
        super().__init__(*args)
        self.setupUi(self)

        self.pushButton_1.clicked.connect(self.executar(self.trabalho, 1))
        self.pushButton_2.clicked.connect(self.executar(self.trabalho, 2))

    def trabalho(self, indice: int):
        # utilizando o indice para determinar qual botão foi pressionado, para determinar qual botão, label e Thread/Worker será manipulado,
        #   conforme if/elif/else abaixo
        if indice == 1:
            label = self.label_1
            botao = self.pushButton_1
            # criando uma instância do Worker e do QThread. Essas instâncias não podem serem criadas na variável local do método, devem serem criadas
            #   como atributos da classe pelo self. Do contrário, a Thread será interrompida anter do final da execução.
            self.thread_1 = QThread()
            self.worker_1 = Worker()
            # passando as instâncias já criadas do Worker e QThread para variáveis, apenas para deixar as linhas do código mais enxutas
            thr = self.thread_1
            wor = self.worker_1
        elif indice == 2:
            label = self.label_2
            botao = self.pushButton_2
            # criando uma instância do Worker e do QThread. Essas instâncias não podem serem criadas na variável local do método, devem serem criadas
            #   como atributos da classe pelo self. Do contrário, a Thread será interrompida anter do final da execução.
            self.thread_2 = QThread()
            self.worker_2 = Worker()
            # passando as instâncias já criadas do Worker e QThread para variáveis, apenas para deixar as linhas do código mais enxutas
            thr = self.thread_2
            wor = self.worker_2
        else:
            return

        # 5 passos importantes para início e fim da Thread e Worker com segurança:

        # 1 - mover o Work para dentro da Thread
        wor.moveToThread(thr)
        # 2 - quando iniciar a Thread, será executado o método criado na Worker
        thr.started.connect(wor.trabalho)
        # 3 - quando terminar o Worker (o método criado), a Thread será fechada
        wor.finalizado.connect(thr.quit)
        # 4 - garantir que, quando terminar o Worker, o mesmo será deletado da memória RAM
        wor.finalizado.connect(wor.deleteLater)
        # 5 - garantir que, quando terminar a Thread, a mesma será deletada da memória RAM
        thr.finished.connect(thr.deleteLater)

        # configurar a ação quando os Signals de início, progresso e fim forem emitidos do Worker, neste caso, será chamado um método para
        #   exibir informações da label correta, de acordo com o indice
        wor.iniciado.connect(self.print_trabalho(indice, label))
        wor.progresso.connect(self.print_trabalho(indice, label))
        wor.finalizado.connect(self.print_trabalho(indice, label))

        # configurando mais uma ação no início e no fim do Worker, para desabilitar e reabilitar o botão
        wor.iniciado.connect(self.executar(botao.setEnabled, False))
        wor.finalizado.connect(self.executar(botao.setEnabled, True))

        # inicia a execução da Thread
        thr.start()

    # método para adiar execução de funções, quando o Signal não emitirá um retorno de valor, ou esse valor não será utilizado
    def executar(self, func, *args):
        @Slot()
        def inner():
            return func(*args)
        return inner

    # método para adiar execução de funções, quando o Signal emitirá um retorno de valor, e esse valor será utilizado
    def print_trabalho(self, indice: int, label: QLabel):
        # retorno de valor emitido pelo Signal, entrando como argumento na função inner
        @Slot(str)
        def inner(texto: str):
            texto = f'T{indice} {texto}'
            print(texto)
            label.setText(texto)
        return inner


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()
