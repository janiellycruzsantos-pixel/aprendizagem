class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.__salario = 0
        self.alterar_salario(salario)

    def consultar_salario(self):
        return self.__salario

    def alterar_salario(self, salario):
        if salario >= 0:
            self.__salario = salario
        else:
            print("O salário não pode ser negativo.")

    def aumentar_salario(self, porcentagem):
        if porcentagem > 0:
            self.__salario += self.__salario * porcentagem / 100
        else:
            print("A porcentagem deve ser positiva.")


funcionario = Funcionario("Mariana", 2500)
funcionario.aumentar_salario(10)
print("Funcionária:", funcionario.nome)
print("Salário atualizado:", funcionario.consultar_salario())
