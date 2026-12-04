from abc import ABC
from datetime import date

class Pessoa(ABC):
    def __init__(self, nome:str, nascimento:int):
        self._nome = nome
        self._nascimento = None
        self._idade = None
        self.nascimento = nascimento

    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, ano):
        if ano < date.today().year:
            self._nascimento = ano
        else:
            raise ValueError('Ano de nascimento invalido.')

    @property
    def idade(self):
        return date.today().year - self._nascimento

    @idade.setter
    def idade(self, idade):
        raise PermissionError('Você não tem permissão para alterar esse campo.')


class Aluno(Pessoa):

    cursos_oficiais = ['ADS', 'ADM', 'FINANCIAS', 'ENGENHARIA']

    def __init__(self, nome:str, nascimento:int, curso:str):
        super().__init__(nome, nascimento)
        self._curso = None
        self.curso = curso

    @property
    def curso(self):
        return self._curso

    @curso.setter
    def curso(self, curso):
        if curso in self.cursos_oficiais:
            self._curso = curso
        else:
            raise ValueError(f'Curso invalido. O curso {curso} não esta na lista de cursos oficiais.')

    def add_curso(self, curso:str):
        curso = curso.strip().upper()
        if 3 <= len(curso) <= 5 and curso not in self.cursos_oficiais:
            self.cursos_oficiais.append(curso)
        else:
            raise ValueError(f'O nome {curso} do curso não é valido.')
