# thread com PySide6
# exemplo das aulas 387, 388 do curso da Udemy
# exemplo usando QObject e QThread do PySide6 - criando Worker com Signal


from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtCore import Slot, QObject, QThread, Signal
from aula250_ui import Ui_widget
from sys import argv
import time


# criando um Worker, herdando de QObject
class Worker1(QObject):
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


class Worker2(QObject):
    iniciado = Signal(str)
    progresso = Signal(str)
    finalizado = Signal(str)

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

        self.pushButton_1.clicked.connect(self.trabalho1)
        self.pushButton_2.clicked.connect(self.trabalho2)

    @Slot()
    def trabalho1(self):
        # criando uma instância do Worker e do QThread. Essas instâncias não podem serem criadas na variável local do método, devem serem criadas
        #   como atributos da classe pelo self. Do contrário, a Thread será interrompida anter do final da execução.
        self.worker1 = Worker1()
        self.thread1 = QThread()

        # passando as instâncias já criadas do Worker e QThread para variáveis, apenas para deixar as linhas do código mais enxutas
        wor = self.worker1
        thr = self.thread1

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
        #   exibir informações
        # no trabalho1, foi criado um método para cada Signal, sendo que no início, além de exibir informações, será desabilitado o botão;
        #   e no final, além de exibir informações, será reabilitado o botão.
        wor.iniciado.connect(self.print_trabalho1_inicio)
        wor.progresso.connect(self.print_trabalho1_progresso)
        wor.finalizado.connect(self.print_trabalho1_fim)

        # inicia a execução da Thread
        thr.start()

    # método para ser executado no Signal de início, exibindo informações e desabilitando o botão
    def print_trabalho1_inicio(self, texto: str):
        self.pushButton_1.setEnabled(False)
        texto = 'T1 ' + texto
        print(texto)
        self.label_1.setText(texto)

    # método para ser executado no Signal de progresso, exibindo informações
    def print_trabalho1_progresso(self, texto: str):
        texto = 'T1 ' + texto
        print(texto)
        self.label_1.setText(texto)

    # método para ser executado no Signal de fim, exibindo informações e habilitando o botão
    def print_trabalho1_fim(self, texto: str):
        texto = 'T1 ' + texto
        print(texto)
        self.label_1.setText(texto)
        self.pushButton_1.setEnabled(True)

    @Slot()
    def trabalho2(self):
        self.worker2 = Worker2()
        self.thread2 = QThread()

        wor = self.worker2
        thr = self.thread2

        wor.moveToThread(thr)

        thr.started.connect(wor.trabalho)
        wor.finalizado.connect(thr.quit)
        wor.finalizado.connect(wor.deleteLater)
        thr.finished.connect(thr.deleteLater)

        # configurar a ação quando os Signals de início, progresso e fim forem emitidos do Worker, neste caso, será chamado um método para
        #   exibir informações
        # no trabalho2, foi criado um método para todos os Signals, apenas para exibir informações, e o botão será manipulado mais abaixo.
        wor.iniciado.connect(self.print_trabalho2)
        wor.progresso.connect(self.print_trabalho2)
        wor.finalizado.connect(self.print_trabalho2)

        # configurando mais uma ação no início e no fim do Worker, para desabilitar e reabilitar o botão
        wor.iniciado.connect(self.executar(
            self.pushButton_2.setEnabled, False))
        wor.finalizado.connect(self.executar(
            self.pushButton_2.setEnabled, True))

        thr.start()

    def executar(self, func, *args):
        def inner():
            return func(*args)
        return inner

    # método para ser executado nos Signals, exibindo informações
    def print_trabalho2(self, texto: str):
        texto = 'T2 ' + texto
        print(texto)
        self.label_2.setText(texto)


app = QApplication(argv)
janela = Janela()
janela.show()
app.exec()


'''
Exemplo e comentários adicionais:

        # Isso garante que o widget vai ter uma referência para worker e thread
        worker = self._worker1
        thread = self._thread1

        # Worker é movido para a thread. Todas as funções e métodos do
        # objeto de worker serão executados na thread criado pela QThread.
        worker.moveToThread(thread)

        # Quando uma QThread é iniciada, emite o sinal started automaticamente.
        thread.started.connect(worker.doWork)  # type: ignore

        # O sinal finished é emitido pelo objeto worker quando o trabalho que
        # ele está executando é concluído. Isso aciona o método quit da qthread
        # que interrompe o loop de eventos dela.
        worker.finished.connect(thread.quit)

        # deleteLater solicita a exclusão do objeto worker do sistema de
        # gerenciamento de memória do Python. Quando o worker finaliza, ele
        # emite um sinal finished que vai executar o método deleteLater.
        # Isso garante que objetos sejam removidos da memória corretamente.
        thread.finished.connect(thread.deleteLater)  # type: ignore
        worker.finished.connect(worker.deleteLater)

        # Aqui estão seus métodos e início, meio e fim
        # execute o que quiser
        worker.started.connect(self.worker1Started)
        worker.progressed.connect(self.worker1Progressed)
        worker.finished.connect(self.worker1Finished)

        # Inicie a thread
        thread.start()
'''
