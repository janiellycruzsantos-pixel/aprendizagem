from abc import ABC, abstractmethod


class Funcionario(ABC):
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    @abstractmethod
    def calcular_salario(self):
        pass


class FuncionarioCLT(Funcionario):
    def __init__(self, nome, matricula, salario_mensal):
        super().__init__(nome, matricula)
        self.salario_mensal = salario_mensal

    def calcular_salario(self):
        return self.salario_mensal


class FuncionarioPJ(Funcionario):
    def __init__(self, nome, matricula, valor_hora, horas_trabalhadas):
        super().__init__(nome, matricula)
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_salario(self):
        return self.valor_hora * self.horas_trabalhadas


clt = FuncionarioCLT("João", "CLT001", 3000)
pj = FuncionarioPJ("Lucas", "PJ001", 50, 120)
print(clt.nome, "- Salário:", clt.calcular_salario())
print(pj.nome, "- Salário:", pj.calcular_salario())
