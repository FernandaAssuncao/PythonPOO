from functools import singledispatchmethod

class Analisador:
    @singledispatchmethod
    def analisar(self, valor):
        print(f'Não foi possivel analisar o valor {valor}')

    @analisar.register
    def _(self, valor: int):
        print(f'O valor {valor} é um numero inteiro')

    @analisar.register
    def _(self, valor: float):
        print(f'O valor {valor} é um valor float')

    @analisar.register
    def _(self, valor: dict|list|tuple):
        print(f'O valor {valor} é uma coleção de dados.')
