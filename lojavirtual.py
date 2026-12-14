from abc import ABC, abstractmethod


class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.__preco = 0
        self.__estoque = 0
        self.alterar_preco(preco)
        self.alterar_estoque(estoque)

    def consultar_preco(self):
        return self.__preco

    def alterar_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            print("O preço não pode ser negativo.")

    def consultar_estoque(self):
        return self.__estoque

    def alterar_estoque(self, quantidade):
        if quantidade >= 0:
            self.__estoque = quantidade
        else:
            print("O estoque não pode ser negativo.")

    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self.__estoque += quantidade
        else:
            print("Informe uma quantidade positiva.")

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            print("Informe uma quantidade positiva.")
        elif quantidade > self.__estoque:
            print("Estoque insuficiente.")
        else:
            self.__estoque -= quantidade


class MetodoPagamento(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass


class CartaoCredito(MetodoPagamento):
    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado no cartão de crédito."


class Pix(MetodoPagamento):
    def pagar(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via Pix."


class Boleto(MetodoPagamento):
    def pagar(self, valor):
        return f"Boleto de R$ {valor:.2f} gerado com sucesso."


class Compra:
    def __init__(self, produto, quantidade, metodo_pagamento):
        self.produto = produto
        self.quantidade = quantidade
        self.metodo_pagamento = metodo_pagamento

    def finalizar_compra(self):
        if self.quantidade <= 0:
            return "A quantidade da compra deve ser positiva."
        if self.quantidade > self.produto.consultar_estoque():
            return "Não há estoque suficiente."

        total = self.produto.consultar_preco() * self.quantidade
        self.produto.remover_estoque(self.quantidade)
        return self.metodo_pagamento.pagar(total)


produto = Produto("Fone de ouvido", 120.00, 10)
produto.adicionar_estoque(5)
compra = Compra(produto, 2, Pix())
print(compra.finalizar_compra())
print("Estoque restante:", produto.consultar_estoque())
