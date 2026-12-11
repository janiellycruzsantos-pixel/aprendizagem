from abc import ABC, abstractmethod


class Livro:
    def __init__(self, titulo, autor, quantidade_disponivel):
        self.titulo = titulo
        self.autor = autor
        self.__quantidade_disponivel = max(0, quantidade_disponivel)

    def consultar_quantidade(self):
        return self.__quantidade_disponivel

    def emprestar(self):
        if self.__quantidade_disponivel > 0:
            self.__quantidade_disponivel -= 1
            return "Livro emprestado com sucesso."
        return "Livro indisponível para empréstimo."

    def devolver(self):
        self.__quantidade_disponivel += 1
        return "Livro devolvido com sucesso."


class UsuarioBiblioteca(ABC):
    @abstractmethod
    def consultar_limite_emprestimos(self):
        pass


class Aluno(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 3


class Professor(UsuarioBiblioteca):
    def consultar_limite_emprestimos(self):
        return 5


livro = Livro("Dom Casmurro", "Machado de Assis", 2)
aluno = Aluno()
professor = Professor()
print(livro.emprestar())
print("Disponíveis:", livro.consultar_quantidade())
print("Limite do aluno:", aluno.consultar_limite_emprestimos())
print("Limite do professor:", professor.consultar_limite_emprestimos())
print(livro.devolver())
