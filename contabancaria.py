class ContaBancaria:
    def __init__(self, cliente, saldo=0):
        self.cliente = cliente
        self.__saldo = max(0, saldo)

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Depósito realizado.")
        else:
            print("O depósito deve ser maior que zero.")

    def saque(self, valor):
        if valor <= 0:
            print("O saque deve ser maior que zero.")
        elif valor > self.__saldo:
            print("Saldo insuficiente.")
        else:
            self.__saldo -= valor
            print("Saque realizado.")

    def consultar_saldo(self):
        return self.__saldo


conta = ContaBancaria("Carlos", 500)
conta.depositar(200)
conta.saque(100)
print("Saldo:", conta.consultar_saldo())
