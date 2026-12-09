class Numero():
    def __init__(self) -> None:
        self.x = 5
        ...

    def mudar_numero(self):
        self.x = 10


num = Numero()


num.mudar_numero()


print(num.x)
