from abc import ABC, abstractmethod


class Transporte(ABC):
    def __init__(self, quantidade_passageiros=0):
        self.__quantidade_passageiros = 0
        self.definir_passageiros(quantidade_passageiros)

    def consultar_passageiros(self):
        return self.__quantidade_passageiros

    def definir_passageiros(self, quantidade):
        if quantidade >= 0:
            self.__quantidade_passageiros = quantidade
        else:
            print("A quantidade de passageiros não pode ser negativa.")

    @abstractmethod
    def calcular_tarifa(self):
        pass

    @abstractmethod
    def iniciar_viagem(self):
        pass


class Onibus(Transporte):
    def calcular_tarifa(self):
        return 5.50

    def iniciar_viagem(self):
        return "Viagem de ônibus iniciada."


class Metro(Transporte):
    def calcular_tarifa(self):
        return 5.00

    def iniciar_viagem(self):
        return "Viagem de metrô iniciada."


class Taxi(Transporte):
    def calcular_tarifa(self):
        return 8.00 + (2.50 * self.consultar_passageiros())

    def iniciar_viagem(self):
        return "Viagem de táxi iniciada."


onibus = Onibus(30)
metro = Metro(100)
taxi = Taxi(2)
for transporte in (onibus, metro, taxi):
    print(transporte.iniciar_viagem())
    print("Tarifa:", transporte.calcular_tarifa())
    print("Passageiros:", transporte.consultar_passageiros())
