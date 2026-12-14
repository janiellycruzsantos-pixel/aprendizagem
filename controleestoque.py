class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.__preco = 0
        self.__quantidade = 0
        self.alterar_preco(preco)
        self.alterar_quantidade(quantidade)

    def consultar_preco(self):
        return self.__preco

    def alterar_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("O preço não pode ser negativo.")

    def consultar_quantidade(self):
        return self.__quantidade

    def alterar_quantidade(self, quantidade):
        if quantidade >= 0:
            self.__quantidade = quantidade
        else:
            print("A quantidade não pode ser negativa.")

    def adicionar_unidades(self, quantidade):
        if quantidade > 0:
            self.__quantidade += quantidade
        else:
            print("Informe uma quantidade positiva.")

    def remover_unidades(self, quantidade):
        if quantidade <= 0:
            print("Informe uma quantidade positiva.")
        elif quantidade > self.__quantidade:
            print("Estoque insuficiente.")
        else:
            self.__quantidade -= quantidade

    def exibir_dados(self):
        print("Produto:", self.nome)
        print("Preço:", self.__preco)
        print("Quantidade:", self.__quantidade)


produto = Produto("Teclado", 80.00, 10)
produto.adicionar_unidades(5)
produto.remover_unidades(2)
produto.exibir_dados()
