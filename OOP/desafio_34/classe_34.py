from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome:str = None, salario:float = 1650):
        self.__nome = nome
        self.__salario = salario

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, nome:str):
        self.__nome = nome

    @property
    def salario(self):
        return self.__salario

    @salario.setter
    def salario(self, salario:float):
        if salario > self.__salario:
            self.__salario = salario
        elif salario is None:
            raise ValueError('Impossivel reajustar salario.')
        else:
            raise ValueError('ERRO, o salario não pode ser menor que o atual!')

    @abstractmethod
    def calcular_bonus(self):
        pass

    def __str__(self):
        return f'{self.nome} ganha R${self.salario:.2f}'

class Densenvolvedor(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.10

    def __str__(self):
        return f'{self.nome} ganha R${self.salario:.2f} e o bonus sera de R${self.calcular_bonus():.2f}'

class Gerente(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.15

    def __str__(self):
        return f'{self.nome} ganha R${self.salario:.2f} e o bonus sera de R${self.calcular_bonus():.2f}'


class Desing(Funcionario):
    def calcular_bonus(self):
        return self.salario * 0.08

    def __str__(self):
        return f'{self.nome} ganha R${self.salario:.2f} e o bonus sera de R${self.calcular_bonus():.2f}'
