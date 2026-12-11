class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.__idade = 0
        self.alterar_idade(idade)

    def consultar_idade(self):
        return self.__idade

    def alterar_idade(self, nova_idade):
        if nova_idade >= 0:
            self.__idade = nova_idade
        else:
            print("A idade não pode ser menor que zero.")


pessoa = Pessoa("Ana", 20)
print("Nome:", pessoa.nome)
print("Idade:", pessoa.consultar_idade())
pessoa.alterar_idade(21)
print("Nova idade:", pessoa.consultar_idade())
