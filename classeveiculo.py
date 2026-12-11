from abc import ABC, abstractmethod


class Veiculo(ABC):
    def ligar(self):
        return "Veículo ligado."

    def desligar(self):
        return "Veículo desligado."

    @abstractmethod
    def mover(self):
        pass


class Carro(Veiculo):
    def mover(self):
        return "O carro está se movimentando pelas ruas."


class Moto(Veiculo):
    def mover(self):
        return "A moto está se movimentando."


carro = Carro()
moto = Moto()
print(carro.ligar())
print(carro.mover())
print(moto.mover())
print(carro.desligar())
